"""
File: cli/cli_args.py
命令行参数解析模块。

定义所有支持的子命令（extract/crop/rembg/cropremove/help）及其参数。

子命令与别名:
- extract (-e): 从 PDF 提取页面图片
- detect: 检测图片内容框坐标（半幅左右 / 整幅；默认不落盘，--save 输出标注图）
- crop: 基于 YOLO 检测裁剪内容框
- rembg (-r): 整图去底色/二值化/印章保留
- cropremove (-cr): 复合流程（crop + rembg）
- print: 打印 PDF（仅支持通过 run 命令执行）
- help: 查看命令手册（guji help <command>，内容来自 docs/functions/*.md）

每个子命令的参数定义包含帮助文本（--help 时显示）和类型约束。
所有默认值统一在 CommandArgs._build_args 中维护，此处不设 default。
"""

import argparse
import sys
from pathlib import Path

from cli.config_io import ConfigError
from core.command_spec import REMBG_ALGORITHMS
from utils.help import _DOC_MAP as _HELP_DOC_MAP
from utils.help import process_help_command


def _rembg_algorithm_help() -> str:
    """``--algorithm`` 的帮助文案：按**分类**列出（与界面下拉同一份分组）。"""
    from utils.rembg_algorithms import algorithm_groups

    lines = ["去底色阈值算法（按分类），默认 otsu："]
    for category, items in algorithm_groups():
        lines.append(f"  {category}：" + "/".join(item.key for item in items))
    lines.append("可选：" + "/".join(REMBG_ALGORITHMS))
    return "\n".join(lines)


def _closest_flag(name: str, known: set[str]) -> str | None:
    """在已知参数里找与 `name` 最像的那个（用于"是不是拼错了"的提示）。

    用 `difflib.get_close_matches`；找不到像的就返回 None（不作提示）。
    """
    import difflib

    matches = difflib.get_close_matches(name, sorted(known), n=1, cutoff=0.6)
    return f"--{matches[0]}" if matches else None


class CliArgsParser:
    """包装 argparse，定义程序支持的子命令与参数。"""

    def __init__(self):
        """构造 CLI 参数解析器。

        创建 CliArgsParser 实例时即构建并配置好 argparse.ArgumentParser
        及全部子命令（extract/crop/rembg/cropremove/init/run/print/help）。
        """
        self.parser: argparse.ArgumentParser = self.create_parser()

    def _known_flags(self) -> set[str]:
        """本项目支持的全部长参数名（去掉 `--`），供"是不是拼错了"提示用。

        递归遍历主解析器与所有子解析器（`run <cmd>` 是一层子命令）。
        """
        flags: set[str] = set()

        def walk(parser: argparse.ArgumentParser) -> None:
            for action in parser._actions:  # noqa: SLF001 - argparse 没有公开遍历接口
                for option in action.option_strings:
                    if option.startswith("--"):
                        flags.add(option[2:])
                if isinstance(action, argparse._SubParsersAction):  # noqa: SLF001
                    for sub in action.choices.values():
                        walk(sub)

        walk(self.parser)
        return flags

    def create_parser(self) -> argparse.ArgumentParser:
        """创建并配置 argparse.ArgumentParser 以及所有子命令。

        备注：使用 `add_help=False` 并自定义 `-h/--help`，以便统一使用 `utils.help` 中的帮助显示逻辑。
        """
        parser = argparse.ArgumentParser(
            prog="guji",
            add_help=False,  # 交由自定义帮助处理
            description="古籍处理命令行工具",
            formatter_class=argparse.RawDescriptionHelpFormatter,
            epilog="""使用 'guji help' 查看详细帮助\n使用 'guji help <command>' 查看命令手册""",
        )

        # 基本全局开关（帮助/版本）
        parser.add_argument("-h", "--help", action="store_true", help="显示帮助")
        parser.add_argument("-v", "--version", action="store_true", help="显示版本")

        # 子命令容器
        subparsers = parser.add_subparsers(dest="command", help="要执行的功能")

        # ============ extract ============
        extract_parser = subparsers.add_parser(
            "extract", aliases=["-e"], help="从 PDF/DjVu 提取图片", add_help=False
        )
        extract_parser.add_argument(
            "-i", "--input", type=Path, help="PDF/DjVu 文件路径或包含它们的目录"
        )
        extract_parser.add_argument("-o", "--output", help="输出目录名称")
        extract_parser.add_argument("--zoom", type=int, help="缩放因子")
        extract_parser.add_argument(
            "--dpi", type=int,
            help="整页渲染的 DPI 下限（默认 300，内嵌图路径不生效；DjVu 不适用）",
        )
        # default=None 很关键：argparse 的 store_true 自带 default=False，
        # 会把 CommandArgs 里 quick 的默认值 True 顶掉（结果 CLI 恒为 quick=False，
        # 与文档不符）。留 None 才能让"默认开启"生效。
        extract_parser.add_argument(
            "--quick", action="store_true", dest="quick", default=None,
            help="快速模式（默认开启）：优先取 PDF 内嵌的 jpg/png 图（DjVu 忽略）",
        )
        extract_parser.add_argument(
            "--no-quick", action="store_false", dest="quick", default=None,
            help="关闭快速模式，始终整页渲染",
        )
        extract_parser.add_argument(
            "--ext", choices=["jpg", "png", "tiff"], help="输出格式"
        )
        extract_parser.add_argument("--pages", help='页码: "1,2,5-7"')
        extract_parser.add_argument("--start", type=int, help="起始页码")
        extract_parser.add_argument("--end", type=int, help="结束页码")
        extract_parser.add_argument("--workers", type=int, help="线程数")
        extract_parser.add_argument("--batch-size", type=int, help="批量大小")
        extract_parser.add_argument("--clean", action="store_true", help="清空输出目录")
        extract_parser.add_argument("--config", type=Path, help="配置文件路径")

        # ============ detect ============
        # 默认只检测并输出坐标，不产出文件；--save 时把标注图落地。
        # crop / cropremove 内部的检测与这里同源（functions.detect）。
        detect_parser = subparsers.add_parser(
            "detect", help="检测图片内容框坐标（半幅左右 / 整幅；可选落地标注图）", add_help=False
        )
        detect_parser.add_argument("-i", "--input", type=Path, help="图片文件或目录")
        detect_parser.add_argument(
            "-o",
            "--output",
            help="标注图输出根目录（仅 --save 时生效；其下自动追加 detect 子目录）",
        )
        detect_parser.add_argument(
            "--save",
            action="store_true",
            help="把检测结果画到图片上并保存（默认关闭，只输出坐标不落盘）",
        )
        detect_parser.add_argument(
            "--ext", choices=["jpg", "png", "tiff"], help="标注图格式（默认 png）"
        )
        detect_parser.add_argument("--workers", type=int, help="线程数")
        detect_parser.add_argument("--clean", action="store_true", help="清空输出目录")
        detect_parser.add_argument("--config", type=Path, help="配置文件路径")

        # ============ crop ============
        crop_parser = subparsers.add_parser("crop", help="裁剪文字区域", add_help=False)
        crop_parser.add_argument("-i", "--input", type=Path, help="图片文件或目录")
        crop_parser.add_argument("-o", "--output", help="输出目录名称")
        crop_parser.add_argument("--clean", action="store_true", help="清空输出目录")
        crop_parser.add_argument(
            "--ext", choices=["jpg", "png", "tiff"], help="输出格式"
        )
        crop_parser.add_argument(
            "--border",
            help="文本框边界控制（mm），默认0（紧裁到文本框外边界）\n"
            "0 = 裁剪到文本框外边界，丢弃外侧区域\n"
            "有值 = 裁剪到外边界并按该值外扩空白边距（mm->px @300dpi）\n"
            "支持4种写法（数字用英文逗号分隔）：\n"
            "1. 单值30 → 四边统一 [30,30,30,30]\n"
            "2. 两值20,30 → 上下20，左右30 [20,30,20,30]\n"
            "3. 三值20,30,25 → 上20，左右30，下25 [20,30,25,30]\n"
            "4. 四值20,30,20,25 → 上20 右30 下20 左25",
        )
        crop_parser.add_argument("--workers", type=int, help="线程数")
        crop_parser.add_argument("--config", type=Path, help="配置文件路径")

        # ============ rembg ============
        rembg_parser = subparsers.add_parser(
            "rembg", aliases=["-r"], help="图片去底色", add_help=False
        )
        rembg_parser.add_argument("-i", "--input", type=Path, help="图片文件或目录")
        rembg_parser.add_argument("-o", "--output", help="输出目录名称")
        rembg_parser.add_argument("--clean", action="store_true", help="清空输出目录")
        rembg_parser.add_argument(
            "--algorithm",
            choices=list(REMBG_ALGORITHMS),
            help=_rembg_algorithm_help(),
        )
        rembg_parser.add_argument(
            "--window",
            type=int,
            help=(
                "局部算法窗口边长（像素，>=3）；不给则取所选算法的推荐值"
                "（Otsu/Sauvola/Wolf 25、Niblack/NICK/Parker 41、Su 21）"
            ),
        )
        rembg_parser.add_argument(
            "--k",
            type=float,
            help=(
                "局部算法灵敏度（0~1）；不给则取所选算法的推荐值"
                "（Niblack/Bernsen 0.40、Howe/Su 0.30、其余 0.20）。"
                "Niblack 内部取负号，Bernsen 映射为对比度下限"
            ),
        )
        rembg_parser.add_argument(
            "--offset",
            type=int,
            help=(
                "阈值偏移量（仅全局算法生效），正数文字加粗变深，负数文字变细，"
                "默认0；局部算法忽略该参数"
            ),
        )
        rembg_parser.add_argument(
            "--type",
            type=int,
            choices=[1, 2, 3],
            help="输出图片类型，默认1\n1 = 8位二值图\n2 = 1bit单色位图\n3 = 8位灰度图",
        )
        rembg_parser.add_argument(
            "--seal",
            action="store_true",
            help="【印章总开关】启用红色印章识别；程序默认关闭印章识别",
        )
        rembg_parser.add_argument(
            "--sealcolor",
            action="store_true",
            help="【印章色彩输出开关】检测到合格印章时输出RGB彩色PNG保留红色",
        )
        rembg_parser.add_argument(
            "--sealarea",
            type=int,
            help="【印章面积阈值】判定为有效印章的最小连通域像素面积，默认80",
        )
        rembg_parser.add_argument(
            "--sealmin-sat",
            type=int,
            help="【红色颜色下限阈值】红色识别最低饱和度(范围0~255)，默认50",
        )
        rembg_parser.add_argument(
            "--blur",
            type=int,
            help="【预处理·可选】阈值前的高斯模糊半径（像素，0~10），0=关闭（默认）",
        )
        rembg_parser.add_argument(
            "--feather",
            type=int,
            help="【后处理·可选】对最终输出整体做高斯羽化（像素，0~10），"
            "0=关闭（默认）；二值/灰度/彩色输出都会继续处理",
        )
        rembg_parser.add_argument(
            "--sample",
            type=int,
            choices=[1, 2, 3, 4],
            help=(
                "【预处理·可选】取样倍数，只有 1/2/3/4 倍四档，1=不取样（默认）；"
                "N>=2 时整页先按 N 倍插值放大再判定、出口缩回原尺寸——倍数越大，"
                "抗锯齿能力越强，速度越慢，生成图片体积越大"
            ),
        )
        rembg_parser.add_argument("--workers", type=int, help="线程数")
        rembg_parser.add_argument("--config", type=Path, help="配置文件路径")

        # ============ cropremove ============
        cropremove_parser = subparsers.add_parser(
            "cropremove",
            aliases=["-cr"],
            help="图片识别并去底色， crop + rembg",
            add_help=False,
        )
        cropremove_parser.add_argument(
            "-i", "--input", type=Path, help="图片文件或目录"
        )
        cropremove_parser.add_argument("-o", "--output", help="输出目录名称")
        cropremove_parser.add_argument(
            "--clean", action="store_true", help="清空输出目录"
        )
        cropremove_parser.add_argument(
            "--offset",
            type=int,
            help="二值阈值偏移量，正数文字加粗变深，负数文字变细，默认0",
        )
        cropremove_parser.add_argument(
            "--type",
            type=int,
            choices=[1, 2, 3],
            help="输出图片类型，默认1\n1 = 8位二值图\n2 = 1bit单色位图\n3 = 8位灰度图",
        )
        cropremove_parser.add_argument(
            "--border",
            help="文本框边界控制（mm），默认0（紧裁到文本框外边界）\n"
            "0 = 裁剪到文本框外边界，丢弃外侧区域\n"
            "有值 = 裁剪到外边界并按该值外扩空白边距（mm->px @300dpi），类比CSS margin\n"
            "支持4种写法（数字用英文逗号分隔）：\n"
            "1. 单值30 → 四边统一 [30,30,30,30]\n"
            "2. 两值20,30 → 上下20，左右30 [20,30,20,30]\n"
            "3. 三值20,30,25 → 上20，左右30，下25 [20,30,25,30]\n"
            "4. 四值20,30,20,25 → 上20 右30 下20 左25",
        )
        cropremove_parser.add_argument(
            "--seal",
            action="store_true",
            help="【印章总开关】启用红色印章识别；程序默认关闭印章识别",
        )
        cropremove_parser.add_argument(
            "--sealcolor",
            action="store_true",
            help="【印章色彩输出开关】检测到合格印章时输出RGB彩色PNG保留红色",
        )
        cropremove_parser.add_argument(
            "--sealarea",
            type=int,
            help="【印章面积阈值】判定为有效印章的最小连通域像素面积，默认80",
        )
        cropremove_parser.add_argument(
            "--sealmin-sat",
            type=int,
            help="【红色颜色下限阈值】红色识别最低饱和度(范围0~255)，默认50",
        )
        cropremove_parser.add_argument("--workers", type=int, help="线程数")
        cropremove_parser.add_argument("--config", type=Path, help="配置文件路径")

        # ============ help ============
        # help 子命令：guji help [command] 查看命令手册，内容来自 docs/functions/<command>.md
        help_parser = subparsers.add_parser("help", help="查看命令手册")
        # ⚠️ 主题清单从 _DOC_MAP 派生（2026-09-26 审计 #11）：写死清单漏了
        #    detect/print——两个都有手册，却不能通过提示被发现
        help_parser.add_argument(
            "topic",
            nargs="?",
            help="命令名称：" + " / ".join(_HELP_DOC_MAP.keys()),
        )

        # ============ init ============
        init_parser = subparsers.add_parser(
            "init",
            help="交互式生成 guji.yaml 配置文件",
            add_help=False,
        )
        init_parser.add_argument(
            "--force", action="store_true", help="强制覆盖已有 guji.yaml"
        )

        init_parser.add_argument(
            "-i",
            "--input",
            type=Path,
            help="原始 PDF 或图片目录（用于配置中的 extract.input）",
        )
        # 注：不再提供 -o/--output——init 从 2026-09 起固定 extract.output=null
        # （输出默认并列在输入旁边），历史上它是个收了值却没人消费的死参数，
        # 帮助文本承诺的功能从未实现（2026-09-26 审计 #6，已删除）。

        # ============ run ============
        # run 子命令：从配置文件加载参数执行子命令
        run_parser = subparsers.add_parser(
            "run",
            help="从配置文件加载参数并执行子命令（例如：guji run crop）",
            add_help=False,
        )
        run_parser.add_argument(
            "subcommand",
            choices=["extract", "detect", "crop", "rembg", "cropremove", "print"],
            help="要执行的子命令名称",
        )
        run_parser.add_argument(
            "--config",
            type=Path,
            default=Path.cwd() / "guji.yaml",
            help="配置文件路径（默认 ./guji.yaml）",
        )
        # 注意：run 不接受其他业务参数，全部从配置读取

        # 在 create_parser 中添加 print 子命令。
        # 注意：这个 parser 只为「注册到 subparsers」而创建（副作用），
        # 后面统一补 -h 的逻辑会自动覆盖到它，故不需要保留变量引用。
        subparsers.add_parser(
            "print",
            help="打印PDF（仅支持通过 run 命令执行）",
            add_help=False,
        )

        # 子命令也补上 -h/--help：主 parser 用 add_help=False 关掉了 argparse
        # 自带的说明，若不在子命令上显式声明，`guji extract -h` 会被当成
        # 未知参数忽略，然后带着缺失参数继续执行
        seen_parsers: set[int] = set()
        for sub in subparsers.choices.values():
            if id(sub) in seen_parsers:
                continue  # 别名与主命令共用同一个 parser 对象
            seen_parsers.add(id(sub))
            if any("-h" in a.option_strings for a in sub._actions):
                continue  # 该子命令已自带 -h（如 help），不重复添加
            sub.add_argument("-h", "--help", action="store_true", help="显示本命令帮助")

        return parser

    def parse_args(self):
        """解析命令行参数并处理别名/帮助命令。

        返回 argparse.Namespace。
        """
        args, unknown_args = self.parser.parse_known_args()
        if unknown_args:
            # ⚠️ 不再"警告后继续"（2026-09-26 审计）：拼错一个参数名（`--bordr`）
            #    以前只是打一行警告就照常跑，参数落到默认值、输出与预期不符却
            #    退出码 0 —— 参数化流水线里极难发现。现在直接当错误，并给出可疑
            #    的候选名（编辑距离最近的那个），让用户一眼看出拼错在哪。
            hints = []
            for unknown in unknown_args:
                # 只看像参数名的 token（`--bordr 20` 里的 `20` 是它的值，别一起报）
                if not unknown.startswith("-"):
                    continue
                name = unknown.split("=", 1)[0].lstrip("-")
                if not name:
                    continue
                best = _closest_flag(name, self._known_flags())
                hints.append(f"{unknown}（是不是 {best}？）" if best else unknown)
            if not hints:
                hints = [a for a in unknown_args]
            raise ConfigError(
                "无法识别的参数：" + "、".join(hints)
                + "。用 --help 查看本命令支持的参数。"
            )

        # -v/--version 标志
        if getattr(args, "version", False):
            process_help_command("version")

        # -h/--help 标志：全局显示总览，子命令上下文显示该命令手册
        if getattr(args, "help", False):
            topic = args.command if args.command not in (None, "help") else None
            if topic is not None and topic not in _HELP_DOC_MAP:
                # run/init 等没有手册文件的命令：打印 argparse 自己的用法，
                # 而不是甩一句「未知主题」（2026-09-26 审计 #11）
                for action in self.parser._actions:
                    if action.dest == "command" and isinstance(action.choices, dict):
                        sub = action.choices.get(topic)
                        if sub is not None:
                            print(sub.format_help())
                            sys.exit(0)
            process_help_command("help" if topic else "-h", topic)

        # help 子命令：提取 topic 传给帮助系统（docs/functions/<topic>.md）
        if args.command == "help":
            topic = getattr(args, "topic", None)
            process_help_command(args.command, topic)

            sys.exit(0)
        # 处理命令别名映射，保持内部使用标准命令名
        alias_map = {
            "-e": "extract",
            "-r": "rembg",
            "-cr": "cropremove",
        }
        if args.command in alias_map:
            args.command = alias_map[args.command]

        return args
