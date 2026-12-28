<!-- 本文件由 tools/gen_api_docs.py 自动生成，请勿手工编辑。修改源码后重跑生成命令即可。 -->

# desktop API 参考

桌面端：GUI 主进程、worker 子进程、存储、界面系统

覆盖 386 个模块、334 个公开类、1728 个公开函数/方法（生成于 2026-12-28）。

> 生成命令：`python tools/gen_api_docs.py`。签名与说明均直接取自源码，表格中标注 _—_ 表示该符号尚未编写 docstring。

## 模块一览

| 模块 | 类 | 函数 |
| --- | --- | --- |
| [`desktop.app`](#desktopapp) | 1 | 9 |
| [`desktop.components.aggregate_create_panel.constants`](#desktopcomponentsaggregate_create_panelconstants) | 0 | 0 |
| [`desktop.components.aggregate_create_panel.panel`](#desktopcomponentsaggregate_create_panelpanel) | 1 | 15 |
| [`desktop.components.aggregate_create_panel.picker`](#desktopcomponentsaggregate_create_panelpicker) | 1 | 5 |
| [`desktop.components.box_kinds`](#desktopcomponentsbox_kinds) | 2 | 8 |
| [`desktop.components.bpmn_editor.constants`](#desktopcomponentsbpmn_editorconstants) | 0 | 0 |
| [`desktop.components.bpmn_editor.editor`](#desktopcomponentsbpmn_editoreditor) | 1 | 18 |
| [`desktop.components.bpmn_editor_panel`](#desktopcomponentsbpmn_editor_panel) | 1 | 6 |
| [`desktop.components.bpmn_palette`](#desktopcomponentsbpmn_palette) | 0 | 4 |
| [`desktop.components.bpmn_view`](#desktopcomponentsbpmn_view) | 1 | 18 |
| [`desktop.components.common.safecomponents`](#desktopcomponentscommonsafecomponents) | 6 | 13 |
| [`desktop.components.create_task_dialog`](#desktopcomponentscreate_task_dialog) | 2 | 22 |
| [`desktop.components.detect_stats`](#desktopcomponentsdetect_stats) | 1 | 8 |
| [`desktop.components.dialog_shell`](#desktopcomponentsdialog_shell) | 0 | 1 |
| [`desktop.components.flow_dialog`](#desktopcomponentsflow_dialog) | 2 | 10 |
| [`desktop.components.imposition.canvas.constants`](#desktopcomponentsimpositioncanvasconstants) | 0 | 0 |
| [`desktop.components.imposition.canvas.widget`](#desktopcomponentsimpositioncanvaswidget) | 1 | 17 |
| [`desktop.components.imposition.confirm_delete`](#desktopcomponentsimpositionconfirm_delete) | 1 | 1 |
| [`desktop.components.imposition.page_list.list_widget`](#desktopcomponentsimpositionpage_listlist_widget) | 1 | 12 |
| [`desktop.components.imposition.page_thumb`](#desktopcomponentsimpositionpage_thumb) | 1 | 19 |
| [`desktop.components.imposition.panel`](#desktopcomponentsimpositionpanel) | 1 | 7 |
| [`desktop.components.imposition.picker.constants`](#desktopcomponentsimpositionpickerconstants) | 0 | 0 |
| [`desktop.components.imposition.picker.dialog`](#desktopcomponentsimpositionpickerdialog) | 1 | 16 |
| [`desktop.components.imposition.view`](#desktopcomponentsimpositionview) | 1 | 19 |
| [`desktop.components.log_panel`](#desktopcomponentslog_panel) | 1 | 10 |
| [`desktop.components.missing_source_prompt`](#desktopcomponentsmissing_source_prompt) | 1 | 7 |
| [`desktop.components.page_nav`](#desktopcomponentspage_nav) | 1 | 5 |
| [`desktop.components.pagination`](#desktopcomponentspagination) | 2 | 11 |
| [`desktop.components.panels.base`](#desktopcomponentspanelsbase) | 1 | 7 |
| [`desktop.components.panels.detect_panel`](#desktopcomponentspanelsdetect_panel) | 1 | 4 |
| [`desktop.components.panels.extract_panel`](#desktopcomponentspanelsextract_panel) | 1 | 1 |
| [`desktop.components.panels.params_spec`](#desktopcomponentspanelsparams_spec) | 0 | 2 |
| [`desktop.components.panels.print_form`](#desktopcomponentspanelsprint_form) | 1 | 1 |
| [`desktop.components.panels.print_inset`](#desktopcomponentspanelsprint_inset) | 1 | 0 |
| [`desktop.components.panels.print_nodes`](#desktopcomponentspanelsprint_nodes) | 2 | 9 |
| [`desktop.components.panels.print_panel`](#desktopcomponentspanelsprint_panel) | 1 | 9 |
| [`desktop.components.panels.print_params`](#desktopcomponentspanelsprint_params) | 0 | 3 |
| [`desktop.components.panels.print_sections`](#desktopcomponentspanelsprint_sections) | 1 | 0 |
| [`desktop.components.panels.print_text_layout`](#desktopcomponentspanelsprint_text_layout) | 1 | 0 |
| [`desktop.components.panels.rembg_panel`](#desktopcomponentspanelsrembg_panel) | 1 | 2 |
| [`desktop.components.panels.rembg_params_memory`](#desktopcomponentspanelsrembg_params_memory) | 0 | 4 |
| [`desktop.components.preview_windows`](#desktopcomponentspreview_windows) | 1 | 5 |
| [`desktop.components.print_insert_dialog`](#desktopcomponentsprint_insert_dialog) | 1 | 3 |
| [`desktop.components.print_manage_dialog.constants`](#desktopcomponentsprint_manage_dialogconstants) | 0 | 0 |
| [`desktop.components.print_manage_dialog.helpers`](#desktopcomponentsprint_manage_dialoghelpers) | 0 | 1 |
| [`desktop.components.print_manage_dialog.panel`](#desktopcomponentsprint_manage_dialogpanel) | 1 | 4 |
| [`desktop.components.progress_row`](#desktopcomponentsprogress_row) | 1 | 8 |
| [`desktop.components.step_bar.bar`](#desktopcomponentsstep_barbar) | 1 | 11 |
| [`desktop.components.step_bar.constants`](#desktopcomponentsstep_barconstants) | 0 | 0 |
| [`desktop.components.step_bar.widgets`](#desktopcomponentsstep_barwidgets) | 1 | 9 |
| [`desktop.components.task_table`](#desktopcomponentstask_table) | 3 | 11 |
| [`desktop.components.update_banner`](#desktopcomponentsupdate_banner) | 1 | 4 |
| [`desktop.components.viewers.edit_sync`](#desktopcomponentsviewersedit_sync) | 0 | 2 |
| [`desktop.components.viewers.extract_viewer`](#desktopcomponentsviewersextract_viewer) | 1 | 11 |
| [`desktop.components.viewers.hint_banner`](#desktopcomponentsviewershint_banner) | 1 | 5 |
| [`desktop.components.viewers.image_actions`](#desktopcomponentsviewersimage_actions) | 1 | 7 |
| [`desktop.components.viewers.image_editor.bake`](#desktopcomponentsviewersimage_editorbake) | 0 | 2 |
| [`desktop.components.viewers.image_editor.canvas.core.assembly`](#desktopcomponentsviewersimage_editorcanvascoreassembly) | 1 | 1 |
| [`desktop.components.viewers.image_editor.canvas.core.border`](#desktopcomponentsviewersimage_editorcanvascoreborder) | 1 | 0 |
| [`desktop.components.viewers.image_editor.canvas.core.context`](#desktopcomponentsviewersimage_editorcanvascorecontext) | 1 | 2 |
| [`desktop.components.viewers.image_editor.canvas.core.image`](#desktopcomponentsviewersimage_editorcanvascoreimage) | 1 | 1 |
| [`desktop.components.viewers.image_editor.canvas.core.tools`](#desktopcomponentsviewersimage_editorcanvascoretools) | 1 | 6 |
| [`desktop.components.viewers.image_editor.canvas.core.view`](#desktopcomponentsviewersimage_editorcanvascoreview) | 1 | 9 |
| [`desktop.components.viewers.image_editor.canvas.core.zoom`](#desktopcomponentsviewersimage_editorcanvascorezoom) | 1 | 6 |
| [`desktop.components.viewers.image_editor.canvas.distortion`](#desktopcomponentsviewersimage_editorcanvasdistortion) | 1 | 1 |
| [`desktop.components.viewers.image_editor.canvas.interaction`](#desktopcomponentsviewersimage_editorcanvasinteraction) | 1 | 7 |
| [`desktop.components.viewers.image_editor.canvas.overlay`](#desktopcomponentsviewersimage_editorcanvasoverlay) | 1 | 0 |
| [`desktop.components.viewers.image_editor.canvas.text`](#desktopcomponentsviewersimage_editorcanvastext) | 1 | 6 |
| [`desktop.components.viewers.image_editor.canvas.transform`](#desktopcomponentsviewersimage_editorcanvastransform) | 1 | 0 |
| [`desktop.components.viewers.image_editor.canvas.transform.backdrop`](#desktopcomponentsviewersimage_editorcanvastransformbackdrop) | 1 | 0 |
| [`desktop.components.viewers.image_editor.canvas.transform.drag`](#desktopcomponentsviewersimage_editorcanvastransformdrag) | 1 | 0 |
| [`desktop.components.viewers.image_editor.canvas.transform.float_preview`](#desktopcomponentsviewersimage_editorcanvastransformfloat_preview) | 1 | 1 |
| [`desktop.components.viewers.image_editor.canvas.transform.guides`](#desktopcomponentsviewersimage_editorcanvastransformguides) | 1 | 0 |
| [`desktop.components.viewers.image_editor.canvas.transform.handles`](#desktopcomponentsviewersimage_editorcanvastransformhandles) | 1 | 0 |
| [`desktop.components.viewers.image_editor.canvas.transform.hit`](#desktopcomponentsviewersimage_editorcanvastransformhit) | 1 | 0 |
| [`desktop.components.viewers.image_editor.canvas.transform.operations`](#desktopcomponentsviewersimage_editorcanvastransformoperations) | 1 | 7 |
| [`desktop.components.viewers.image_editor.canvas.transform.options`](#desktopcomponentsviewersimage_editorcanvastransformoptions) | 1 | 5 |
| [`desktop.components.viewers.image_editor.canvas.transform.pivot`](#desktopcomponentsviewersimage_editorcanvastransformpivot) | 1 | 0 |
| [`desktop.components.viewers.image_editor.canvas.transform.preview`](#desktopcomponentsviewersimage_editorcanvastransformpreview) | 1 | 0 |
| [`desktop.components.viewers.image_editor.canvas.transform.restore`](#desktopcomponentsviewersimage_editorcanvastransformrestore) | 1 | 5 |
| [`desktop.components.viewers.image_editor.canvas.transform.state`](#desktopcomponentsviewersimage_editorcanvastransformstate) | 1 | 5 |
| [`desktop.components.viewers.image_editor.consts`](#desktopcomponentsviewersimage_editorconsts) | 0 | 0 |
| [`desktop.components.viewers.image_editor.content_quad`](#desktopcomponentsviewersimage_editorcontent_quad) | 0 | 7 |
| [`desktop.components.viewers.image_editor.dialog.assembly`](#desktopcomponentsviewersimage_editordialogassembly) | 1 | 1 |
| [`desktop.components.viewers.image_editor.dialog.finish`](#desktopcomponentsviewersimage_editordialogfinish) | 1 | 3 |
| [`desktop.components.viewers.image_editor.dialog.layer_switch`](#desktopcomponentsviewersimage_editordialoglayer_switch) | 1 | 0 |
| [`desktop.components.viewers.image_editor.dialog.layers`](#desktopcomponentsviewersimage_editordialoglayers) | 1 | 1 |
| [`desktop.components.viewers.image_editor.dialog_commit`](#desktopcomponentsviewersimage_editordialog_commit) | 2 | 0 |
| [`desktop.components.viewers.image_editor.dialog_commit.async_apply`](#desktopcomponentsviewersimage_editordialog_commitasync_apply) | 1 | 1 |
| [`desktop.components.viewers.image_editor.dialog_commit.content`](#desktopcomponentsviewersimage_editordialog_commitcontent) | 1 | 1 |
| [`desktop.components.viewers.image_editor.dialog_commit.crop`](#desktopcomponentsviewersimage_editordialog_commitcrop) | 1 | 0 |
| [`desktop.components.viewers.image_editor.dialog_commit.state`](#desktopcomponentsviewersimage_editordialog_commitstate) | 0 | 0 |
| [`desktop.components.viewers.image_editor.dialog_commit.text`](#desktopcomponentsviewersimage_editordialog_committext) | 1 | 0 |
| [`desktop.components.viewers.image_editor.dialog_commit.tool_transition`](#desktopcomponentsviewersimage_editordialog_committool_transition) | 1 | 0 |
| [`desktop.components.viewers.image_editor.dialog_pages`](#desktopcomponentsviewersimage_editordialog_pages) | 1 | 0 |
| [`desktop.components.viewers.image_editor.dialog_toolbar`](#desktopcomponentsviewersimage_editordialog_toolbar) | 1 | 1 |
| [`desktop.components.viewers.image_editor.dialog_undo`](#desktopcomponentsviewersimage_editordialog_undo) | 1 | 0 |
| [`desktop.components.viewers.image_editor.distortion`](#desktopcomponentsviewersimage_editordistortion) | 2 | 14 |
| [`desktop.components.viewers.image_editor.geometry`](#desktopcomponentsviewersimage_editorgeometry) | 0 | 15 |
| [`desktop.components.viewers.image_editor.text_item`](#desktopcomponentsviewersimage_editortext_item) | 1 | 8 |
| [`desktop.components.viewers.image_view.core`](#desktopcomponentsviewersimage_viewcore) | 1 | 18 |
| [`desktop.components.viewers.image_view.edit`](#desktopcomponentsviewersimage_viewedit) | 1 | 8 |
| [`desktop.components.viewers.image_view.render`](#desktopcomponentsviewersimage_viewrender) | 1 | 2 |
| [`desktop.components.viewers.image_view.styles`](#desktopcomponentsviewersimage_viewstyles) | 0 | 3 |
| [`desktop.components.viewers.image_view.zoom`](#desktopcomponentsviewersimage_viewzoom) | 2 | 8 |
| [`desktop.components.viewers.image_viewer.boxes`](#desktopcomponentsviewersimage_viewerboxes) | 1 | 10 |
| [`desktop.components.viewers.image_viewer.core`](#desktopcomponentsviewersimage_viewercore) | 1 | 7 |
| [`desktop.components.viewers.image_viewer.display`](#desktopcomponentsviewersimage_viewerdisplay) | 1 | 5 |
| [`desktop.components.viewers.image_viewer.listing`](#desktopcomponentsviewersimage_viewerlisting) | 1 | 3 |
| [`desktop.components.viewers.image_viewer.pdf`](#desktopcomponentsviewersimage_viewerpdf) | 1 | 3 |
| [`desktop.components.viewers.image_viewer.thumbs`](#desktopcomponentsviewersimage_viewerthumbs) | 1 | 1 |
| [`desktop.components.viewers.image_zoom_dialog.canvas`](#desktopcomponentsviewersimage_zoom_dialogcanvas) | 2 | 21 |
| [`desktop.components.viewers.image_zoom_dialog.consts`](#desktopcomponentsviewersimage_zoom_dialogconsts) | 0 | 0 |
| [`desktop.components.viewers.image_zoom_dialog.dialog`](#desktopcomponentsviewersimage_zoom_dialogdialog) | 1 | 8 |
| [`desktop.components.viewers.image_zoom_dialog.icons`](#desktopcomponentsviewersimage_zoom_dialogicons) | 0 | 3 |
| [`desktop.components.viewers.image_zoom_dialog.io`](#desktopcomponentsviewersimage_zoom_dialogio) | 0 | 5 |
| [`desktop.components.viewers.image_zoom_dialog.popup`](#desktopcomponentsviewersimage_zoom_dialogpopup) | 1 | 3 |
| [`desktop.components.viewers.pdf_viewer`](#desktopcomponentsviewerspdf_viewer) | 1 | 2 |
| [`desktop.components.viewers.print_layout_canvas.canvas`](#desktopcomponentsviewersprint_layout_canvascanvas) | 1 | 12 |
| [`desktop.components.viewers.print_layout_canvas.constants`](#desktopcomponentsviewersprint_layout_canvasconstants) | 0 | 0 |
| [`desktop.components.viewers.print_layout_canvas.geometry`](#desktopcomponentsviewersprint_layout_canvasgeometry) | 1 | 0 |
| [`desktop.components.viewers.print_layout_canvas.mouse`](#desktopcomponentsviewersprint_layout_canvasmouse) | 1 | 6 |
| [`desktop.components.viewers.print_layout_canvas.paint`](#desktopcomponentsviewersprint_layout_canvaspaint) | 1 | 1 |
| [`desktop.components.viewers.print_preview.export`](#desktopcomponentsviewersprint_previewexport) | 1 | 1 |
| [`desktop.components.viewers.print_preview.layout`](#desktopcomponentsviewersprint_previewlayout) | 1 | 2 |
| [`desktop.components.viewers.print_preview.thumbs`](#desktopcomponentsviewersprint_previewthumbs) | 1 | 1 |
| [`desktop.components.viewers.print_preview.widget`](#desktopcomponentsviewersprint_previewwidget) | 1 | 11 |
| [`desktop.components.viewers.rembg_viewer.core`](#desktopcomponentsviewersrembg_viewercore) | 1 | 16 |
| [`desktop.components.viewers.rembg_viewer.entries`](#desktopcomponentsviewersrembg_viewerentries) | 1 | 0 |
| [`desktop.components.viewers.rembg_viewer.thumbs`](#desktopcomponentsviewersrembg_viewerthumbs) | 1 | 3 |
| [`desktop.components.viewers.thumb_strip`](#desktopcomponentsviewersthumb_strip) | 1 | 23 |
| [`desktop.components.viewers.thumbs_loader`](#desktopcomponentsviewersthumbs_loader) | 1 | 1 |
| [`desktop.components.yolo_export_dialog`](#desktopcomponentsyolo_export_dialog) | 1 | 6 |
| [`desktop.entry`](#desktopentry) | 0 | 1 |
| [`desktop.modules`](#desktopmodules) | 1 | 1 |
| [`desktop.modules.base`](#desktopmodulesbase) | 2 | 24 |
| [`desktop.modules.detect.page`](#desktopmodulesdetectpage) | 1 | 0 |
| [`desktop.modules.detect.page.constants`](#desktopmodulesdetectpageconstants) | 0 | 0 |
| [`desktop.modules.detect.page.mixin_core`](#desktopmodulesdetectpagemixin_core) | 1 | 2 |
| [`desktop.modules.detect.page.mixin_export`](#desktopmodulesdetectpagemixin_export) | 1 | 4 |
| [`desktop.modules.detect.page.mixin_geometry`](#desktopmodulesdetectpagemixin_geometry) | 1 | 0 |
| [`desktop.modules.detect.page.mixin_view`](#desktopmodulesdetectpagemixin_view) | 1 | 15 |
| [`desktop.modules.extract.page`](#desktopmodulesextractpage) | 1 | 5 |
| [`desktop.modules.imposition.page`](#desktopmodulesimpositionpage) | 1 | 1 |
| [`desktop.modules.imposition.page.constants`](#desktopmodulesimpositionpageconstants) | 0 | 0 |
| [`desktop.modules.imposition.page.mixin_export`](#desktopmodulesimpositionpagemixin_export) | 1 | 3 |
| [`desktop.modules.imposition.page.mixin_layout`](#desktopmodulesimpositionpagemixin_layout) | 1 | 0 |
| [`desktop.modules.imposition.page.mixin_pages`](#desktopmodulesimpositionpagemixin_pages) | 1 | 0 |
| [`desktop.modules.imposition.page.mixin_preview`](#desktopmodulesimpositionpagemixin_preview) | 1 | 1 |
| [`desktop.modules.imposition.page.mixin_sources`](#desktopmodulesimpositionpagemixin_sources) | 1 | 0 |
| [`desktop.modules.imposition.page.mixin_thumbs`](#desktopmodulesimpositionpagemixin_thumbs) | 1 | 0 |
| [`desktop.modules.imposition.page.mixin_ui`](#desktopmodulesimpositionpagemixin_ui) | 1 | 4 |
| [`desktop.modules.imposition.page.paths`](#desktopmodulesimpositionpagepaths) | 0 | 2 |
| [`desktop.modules.print.page`](#desktopmodulesprintpage) | 1 | 4 |
| [`desktop.modules.rembg.live`](#desktopmodulesrembglive) | 1 | 0 |
| [`desktop.modules.rembg.page`](#desktopmodulesrembgpage) | 1 | 5 |
| [`desktop.modules.thumb_source`](#desktopmodulesthumb_source) | 1 | 4 |
| [`desktop.pages.createtask.page`](#desktoppagescreatetaskpage) | 1 | 9 |
| [`desktop.pages.modulehub.page`](#desktoppagesmodulehubpage) | 1 | 3 |
| [`desktop.pages.taskdetail.detect`](#desktoppagestaskdetaildetect) | 1 | 0 |
| [`desktop.pages.taskdetail.detect.box_cache`](#desktoppagestaskdetaildetectbox_cache) | 1 | 0 |
| [`desktop.pages.taskdetail.detect.boxes`](#desktoppagestaskdetaildetectboxes) | 1 | 10 |
| [`desktop.pages.taskdetail.detect.cache`](#desktoppagestaskdetaildetectcache) | 1 | 2 |
| [`desktop.pages.taskdetail.detect.modes`](#desktoppagestaskdetaildetectmodes) | 1 | 0 |
| [`desktop.pages.taskdetail.detect.process`](#desktoppagestaskdetaildetectprocess) | 1 | 0 |
| [`desktop.pages.taskdetail.detect.stats`](#desktoppagestaskdetaildetectstats) | 1 | 0 |
| [`desktop.pages.taskdetail.detect.yolo`](#desktoppagestaskdetaildetectyolo) | 1 | 1 |
| [`desktop.pages.taskdetail.flow_mixin`](#desktoppagestaskdetailflow_mixin) | 1 | 0 |
| [`desktop.pages.taskdetail.history`](#desktoppagestaskdetailhistory) | 1 | 0 |
| [`desktop.pages.taskdetail.imposition.detail`](#desktoppagestaskdetailimpositiondetail) | 1 | 0 |
| [`desktop.pages.taskdetail.imposition.document`](#desktoppagestaskdetailimpositiondocument) | 1 | 0 |
| [`desktop.pages.taskdetail.imposition.mixin`](#desktoppagestaskdetailimpositionmixin) | 2 | 0 |
| [`desktop.pages.taskdetail.imposition.node_visibility`](#desktoppagestaskdetailimpositionnode_visibility) | 1 | 1 |
| [`desktop.pages.taskdetail.imposition.print_source`](#desktoppagestaskdetailimpositionprint_source) | 1 | 0 |
| [`desktop.pages.taskdetail.imposition.sources`](#desktoppagestaskdetailimpositionsources) | 1 | 5 |
| [`desktop.pages.taskdetail.imposition_layout.compose`](#desktoppagestaskdetailimposition_layoutcompose) | 1 | 1 |
| [`desktop.pages.taskdetail.imposition_layout.constants`](#desktoppagestaskdetailimposition_layoutconstants) | 0 | 0 |
| [`desktop.pages.taskdetail.imposition_layout.layout_ops`](#desktoppagestaskdetailimposition_layoutlayout_ops) | 1 | 0 |
| [`desktop.pages.taskdetail.imposition_layout.mixin`](#desktoppagestaskdetailimposition_layoutmixin) | 1 | 0 |
| [`desktop.pages.taskdetail.imposition_layout.persist`](#desktoppagestaskdetailimposition_layoutpersist) | 1 | 0 |
| [`desktop.pages.taskdetail.imposition_layout.preview`](#desktoppagestaskdetailimposition_layoutpreview) | 1 | 1 |
| [`desktop.pages.taskdetail.imposition_pages.mixin`](#desktoppagestaskdetailimposition_pagesmixin) | 1 | 0 |
| [`desktop.pages.taskdetail.imposition_pages.page_ops`](#desktoppagestaskdetailimposition_pagespage_ops) | 1 | 0 |
| [`desktop.pages.taskdetail.imposition_pages.picker`](#desktoppagestaskdetailimposition_pagespicker) | 1 | 0 |
| [`desktop.pages.taskdetail.imposition_pages.state`](#desktoppagestaskdetailimposition_pagesstate) | 1 | 0 |
| [`desktop.pages.taskdetail.imposition_pages.thumbnails`](#desktoppagestaskdetailimposition_pagesthumbnails) | 1 | 0 |
| [`desktop.pages.taskdetail.manifest.aggregate`](#desktoppagestaskdetailmanifestaggregate) | 1 | 2 |
| [`desktop.pages.taskdetail.manifest.pages`](#desktoppagestaskdetailmanifestpages) | 1 | 3 |
| [`desktop.pages.taskdetail.manifest.reconcile`](#desktoppagestaskdetailmanifestreconcile) | 0 | 1 |
| [`desktop.pages.taskdetail.manifest.source_pick`](#desktoppagestaskdetailmanifestsource_pick) | 1 | 2 |
| [`desktop.pages.taskdetail.manifest.source_prompt`](#desktoppagestaskdetailmanifestsource_prompt) | 1 | 0 |
| [`desktop.pages.taskdetail.manifest.sync`](#desktoppagestaskdetailmanifestsync) | 1 | 0 |
| [`desktop.pages.taskdetail.manifest.thumbs`](#desktoppagestaskdetailmanifestthumbs) | 1 | 0 |
| [`desktop.pages.taskdetail.manifest.widget`](#desktoppagestaskdetailmanifestwidget) | 1 | 0 |
| [`desktop.pages.taskdetail.page.constants`](#desktoppagestaskdetailpageconstants) | 0 | 0 |
| [`desktop.pages.taskdetail.page.edit_menu`](#desktoppagestaskdetailpageedit_menu) | 1 | 4 |
| [`desktop.pages.taskdetail.page.lifecycle`](#desktoppagestaskdetailpagelifecycle) | 1 | 3 |
| [`desktop.pages.taskdetail.page.nodes`](#desktoppagestaskdetailpagenodes) | 1 | 15 |
| [`desktop.pages.taskdetail.page.page_preview`](#desktoppagestaskdetailpagepage_preview) | 1 | 1 |
| [`desktop.pages.taskdetail.page.run_control`](#desktoppagestaskdetailpagerun_control) | 1 | 0 |
| [`desktop.pages.taskdetail.page.stage_state`](#desktoppagestaskdetailpagestage_state) | 1 | 0 |
| [`desktop.pages.taskdetail.page.stage_switch`](#desktoppagestaskdetailpagestage_switch) | 1 | 0 |
| [`desktop.pages.taskdetail.page.task_switch`](#desktoppagestaskdetailpagetask_switch) | 1 | 1 |
| [`desktop.pages.taskdetail.page.widget`](#desktoppagestaskdetailpagewidget) | 1 | 7 |
| [`desktop.pages.taskdetail.params_draft`](#desktoppagestaskdetailparams_draft) | 1 | 1 |
| [`desktop.pages.taskdetail.preview`](#desktoppagestaskdetailpreview) | 1 | 2 |
| [`desktop.pages.taskdetail.print_list`](#desktoppagestaskdetailprint_list) | 1 | 0 |
| [`desktop.pages.taskdetail.print_list.constants`](#desktoppagestaskdetailprint_listconstants) | 0 | 0 |
| [`desktop.pages.taskdetail.print_list.entries`](#desktoppagestaskdetailprint_listentries) | 1 | 0 |
| [`desktop.pages.taskdetail.print_list.manage`](#desktoppagestaskdetailprint_listmanage) | 1 | 0 |
| [`desktop.pages.taskdetail.print_list.pdf`](#desktoppagestaskdetailprint_listpdf) | 1 | 3 |
| [`desktop.pages.taskdetail.print_list.thumbs`](#desktoppagestaskdetailprint_listthumbs) | 1 | 0 |
| [`desktop.pages.taskdetail.rembg_live`](#desktoppagestaskdetailrembg_live) | 1 | 0 |
| [`desktop.pages.taskdetail.runner.finish`](#desktoppagestaskdetailrunnerfinish) | 1 | 0 |
| [`desktop.pages.taskdetail.runner.launch`](#desktoppagestaskdetailrunnerlaunch) | 1 | 1 |
| [`desktop.pages.taskdetail.runner.process_io`](#desktoppagestaskdetailrunnerprocess_io) | 1 | 1 |
| [`desktop.pages.taskdetail.runner.progress_ui`](#desktoppagestaskdetailrunnerprogress_ui) | 1 | 0 |
| [`desktop.pages.taskdetail.runner.stage_exec`](#desktoppagestaskdetailrunnerstage_exec) | 1 | 0 |
| [`desktop.pages.taskdetail.runner.widget`](#desktoppagestaskdetailrunnerwidget) | 1 | 0 |
| [`desktop.pages.taskdetail.runner.worker_events`](#desktoppagestaskdetailrunnerworker_events) | 1 | 0 |
| [`desktop.pages.taskdetail.runner.worker_output`](#desktoppagestaskdetailrunnerworker_output) | 1 | 0 |
| [`desktop.pages.taskdetail.submit`](#desktoppagestaskdetailsubmit) | 1 | 5 |
| [`desktop.pages.taskdetail.view`](#desktoppagestaskdetailview) | 1 | 0 |
| [`desktop.pages.taskdetail.view.controls`](#desktoppagestaskdetailviewcontrols) | 1 | 0 |
| [`desktop.pages.taskdetail.view.header`](#desktoppagestaskdetailviewheader) | 1 | 1 |
| [`desktop.pages.taskdetail.view.lazy_host`](#desktoppagestaskdetailviewlazy_host) | 1 | 4 |
| [`desktop.pages.taskdetail.view.panels`](#desktoppagestaskdetailviewpanels) | 1 | 0 |
| [`desktop.pages.taskdetail.view.previews`](#desktoppagestaskdetailviewpreviews) | 1 | 0 |
| [`desktop.pages.taskdetail.view.step_bar`](#desktoppagestaskdetailviewstep_bar) | 1 | 0 |
| [`desktop.pages.taskflow.page`](#desktoppagestaskflowpage) | 1 | 2 |
| [`desktop.pages.tasklist.page.constants`](#desktoppagestasklistpageconstants) | 0 | 0 |
| [`desktop.pages.tasklist.page.importing`](#desktoppagestasklistpageimporting) | 1 | 4 |
| [`desktop.pages.tasklist.page.rows`](#desktoppagestasklistpagerows) | 1 | 2 |
| [`desktop.pages.tasklist.page.view`](#desktoppagestasklistpageview) | 1 | 0 |
| [`desktop.pages.tasklist.page.widget`](#desktoppagestasklistpagewidget) | 1 | 2 |
| [`desktop.services.aggregate_ingest`](#desktopservicesaggregate_ingest) | 3 | 8 |
| [`desktop.services.background_tasks`](#desktopservicesbackground_tasks) | 1 | 11 |
| [`desktop.services.detect_export`](#desktopservicesdetect_export) | 0 | 7 |
| [`desktop.services.font_catalog`](#desktopservicesfont_catalog) | 1 | 11 |
| [`desktop.services.imposition.auto`](#desktopservicesimpositionauto) | 0 | 3 |
| [`desktop.services.imposition.compose`](#desktopservicesimpositioncompose) | 0 | 6 |
| [`desktop.services.imposition.compose_proc`](#desktopservicesimpositioncompose_proc) | 0 | 2 |
| [`desktop.services.imposition.constants`](#desktopservicesimpositionconstants) | 0 | 0 |
| [`desktop.services.imposition.document`](#desktopservicesimpositiondocument) | 0 | 11 |
| [`desktop.services.imposition.fingerprint`](#desktopservicesimpositionfingerprint) | 0 | 1 |
| [`desktop.services.imposition.images`](#desktopservicesimpositionimages) | 0 | 4 |
| [`desktop.services.imposition.layout`](#desktopservicesimpositionlayout) | 0 | 8 |
| [`desktop.services.imposition.sources`](#desktopservicesimpositionsources) | 0 | 3 |
| [`desktop.services.imposition_insert`](#desktopservicesimposition_insert) | 0 | 5 |
| [`desktop.services.print_plan`](#desktopservicesprint_plan) | 0 | 10 |
| [`desktop.services.rembg_export`](#desktopservicesrembg_export) | 0 | 7 |
| [`desktop.services.rembg_groups`](#desktopservicesrembg_groups) | 1 | 4 |
| [`desktop.services.rembg_live`](#desktopservicesrembg_live) | 0 | 1 |
| [`desktop.services.stale_chain`](#desktopservicesstale_chain) | 0 | 5 |
| [`desktop.services.submit_state`](#desktopservicessubmit_state) | 0 | 1 |
| [`desktop.services.yolo_prewarm`](#desktopservicesyolo_prewarm) | 0 | 4 |
| [`desktop.settings.config`](#desktopsettingsconfig) | 1 | 9 |
| [`desktop.settings.location`](#desktopsettingslocation) | 2 | 8 |
| [`desktop.settings.page`](#desktopsettingspage) | 1 | 2 |
| [`desktop.shell.constants`](#desktopshellconstants) | 0 | 0 |
| [`desktop.shell.create_flow`](#desktopshellcreate_flow) | 1 | 5 |
| [`desktop.shell.feature_pages`](#desktopshellfeature_pages) | 1 | 7 |
| [`desktop.shell.navigation`](#desktopshellnavigation) | 1 | 4 |
| [`desktop.shell.task_pages`](#desktopshelltask_pages) | 2 | 9 |
| [`desktop.shell.widget`](#desktopshellwidget) | 1 | 3 |
| [`desktop.single_instance`](#desktopsingle_instance) | 0 | 6 |
| [`desktop.stages.detect_stage`](#desktopstagesdetect_stage) | 0 | 4 |
| [`desktop.stages.events`](#desktopstagesevents) | 2 | 9 |
| [`desktop.stages.generic_stage`](#desktopstagesgeneric_stage) | 0 | 2 |
| [`desktop.stages.print_stage`](#desktopstagesprint_stage) | 0 | 3 |
| [`desktop.stages.rembg_stage`](#desktopstagesrembg_stage) | 0 | 1 |
| [`desktop.steps.aggregate`](#desktopstepsaggregate) | 0 | 6 |
| [`desktop.steps.bpmn_diagram.constants`](#desktopstepsbpmn_diagramconstants) | 0 | 0 |
| [`desktop.steps.bpmn_diagram.diagram`](#desktopstepsbpmn_diagramdiagram) | 1 | 0 |
| [`desktop.steps.bpmn_diagram.elements`](#desktopstepsbpmn_diagramelements) | 3 | 2 |
| [`desktop.steps.bpmn_diagram.helpers`](#desktopstepsbpmn_diagramhelpers) | 0 | 2 |
| [`desktop.steps.control`](#desktopstepscontrol) | 1 | 13 |
| [`desktop.steps.flow.constants`](#desktopstepsflowconstants) | 0 | 0 |
| [`desktop.steps.flow.definition`](#desktopstepsflowdefinition) | 1 | 15 |
| [`desktop.steps.flow.layout`](#desktopstepsflowlayout) | 1 | 11 |
| [`desktop.steps.flow.model`](#desktopstepsflowmodel) | 2 | 1 |
| [`desktop.steps.flow.serialization`](#desktopstepsflowserialization) | 1 | 4 |
| [`desktop.steps.kernel`](#desktopstepskernel) | 5 | 11 |
| [`desktop.steps.ports.connections`](#desktopstepsportsconnections) | 0 | 16 |
| [`desktop.steps.ports.constants`](#desktopstepsportsconstants) | 0 | 0 |
| [`desktop.steps.ports.declaration`](#desktopstepsportsdeclaration) | 0 | 8 |
| [`desktop.steps.ports.locations`](#desktopstepsportslocations) | 0 | 10 |
| [`desktop.steps.ports.nodes`](#desktopstepsportsnodes) | 0 | 7 |
| [`desktop.steps.process`](#desktopstepsprocess) | 1 | 7 |
| [`desktop.steps.scheduler`](#desktopstepsscheduler) | 2 | 16 |
| [`desktop.steps.source_zone.constants`](#desktopstepssource_zoneconstants) | 0 | 0 |
| [`desktop.steps.source_zone.events`](#desktopstepssource_zoneevents) | 1 | 9 |
| [`desktop.steps.spec.catalog`](#desktopstepsspeccatalog) | 0 | 1 |
| [`desktop.steps.spec.constants`](#desktopstepsspecconstants) | 0 | 0 |
| [`desktop.steps.spec.step_spec`](#desktopstepsspecstep_spec) | 1 | 21 |
| [`desktop.steps.validate`](#desktopstepsvalidate) | 1 | 2 |
| [`desktop.store.annotations`](#desktopstoreannotations) | 1 | 18 |
| [`desktop.store.drafts`](#desktopstoredrafts) | 1 | 5 |
| [`desktop.store.imposition`](#desktopstoreimposition) | 1 | 4 |
| [`desktop.store.json_io`](#desktopstorejson_io) | 0 | 8 |
| [`desktop.store.pages`](#desktopstorepages) | 1 | 9 |
| [`desktop.store.runs`](#desktopstoreruns) | 1 | 12 |
| [`desktop.store.store`](#desktopstorestore) | 1 | 1 |
| [`desktop.store.tasks`](#desktopstoretasks) | 1 | 0 |
| [`desktop.store.tasks.base`](#desktopstoretasksbase) | 1 | 0 |
| [`desktop.store.tasks.diagram`](#desktopstoretasksdiagram) | 1 | 5 |
| [`desktop.store.tasks.inputs`](#desktopstoretasksinputs) | 1 | 15 |
| [`desktop.store.tasks.paths`](#desktopstoretaskspaths) | 1 | 40 |
| [`desktop.store.tasks.readiness`](#desktopstoretasksreadiness) | 1 | 4 |
| [`desktop.store.tasks.records`](#desktopstoretasksrecords) | 1 | 12 |
| [`desktop.store.tasks.scheduling`](#desktopstoretasksscheduling) | 1 | 5 |
| [`desktop.store.ui_state`](#desktopstoreui_state) | 1 | 13 |
| [`desktop.ui.check_group`](#desktopuicheck_group) | 1 | 6 |
| [`desktop.ui.color_picker`](#desktopuicolor_picker) | 5 | 30 |
| [`desktop.ui.confirm_dialog`](#desktopuiconfirm_dialog) | 1 | 5 |
| [`desktop.ui.expose_repaint`](#desktopuiexpose_repaint) | 1 | 4 |
| [`desktop.ui.font_setup`](#desktopuifont_setup) | 2 | 8 |
| [`desktop.ui.fonts`](#desktopuifonts) | 0 | 2 |
| [`desktop.ui.help_dialog.document`](#desktopuihelp_dialogdocument) | 0 | 2 |
| [`desktop.ui.help_dialog.opener`](#desktopuihelp_dialogopener) | 0 | 1 |
| [`desktop.ui.help_dialog.paths`](#desktopuihelp_dialogpaths) | 0 | 3 |
| [`desktop.ui.help_dialog.script`](#desktopuihelp_dialogscript) | 0 | 0 |
| [`desktop.ui.icons`](#desktopuiicons) | 2 | 5 |
| [`desktop.ui.input_watch`](#desktopuiinput_watch) | 1 | 6 |
| [`desktop.ui.log_throttle`](#desktopuilog_throttle) | 1 | 5 |
| [`desktop.ui.menu.about`](#desktopuimenuabout) | 0 | 1 |
| [`desktop.ui.menu.actions`](#desktopuimenuactions) | 0 | 2 |
| [`desktop.ui.menu.constants`](#desktopuimenuconstants) | 0 | 0 |
| [`desktop.ui.menu.data_package`](#desktopuimenudata_package) | 1 | 3 |
| [`desktop.ui.menu.installer`](#desktopuimenuinstaller) | 0 | 1 |
| [`desktop.ui.menu.menus`](#desktopuimenumenus) | 0 | 4 |
| [`desktop.ui.menu.titlebar`](#desktopuimenutitlebar) | 0 | 2 |
| [`desktop.ui.menu.updates`](#desktopuimenuupdates) | 1 | 3 |
| [`desktop.ui.menu.verdicts`](#desktopuimenuverdicts) | 1 | 3 |
| [`desktop.ui.modal_quiet`](#desktopuimodal_quiet) | 1 | 3 |
| [`desktop.ui.native_minimize`](#desktopuinative_minimize) | 0 | 2 |
| [`desktop.ui.qt_log`](#desktopuiqt_log) | 0 | 1 |
| [`desktop.ui.qt_platform`](#desktopuiqt_platform) | 0 | 5 |
| [`desktop.ui.screen_watch`](#desktopuiscreen_watch) | 0 | 2 |
| [`desktop.ui.segmented_toggle`](#desktopuisegmented_toggle) | 1 | 15 |
| [`desktop.ui.style`](#desktopuistyle) | 0 | 3 |
| [`desktop.ui.surface_resume`](#desktopuisurface_resume) | 1 | 9 |
| [`desktop.ui.theme`](#desktopuitheme) | 0 | 3 |
| [`desktop.ui.toast`](#desktopuitoast) | 0 | 1 |
| [`desktop.ui.widgets.combobox`](#desktopuiwidgetscombobox) | 1 | 6 |
| [`desktop.ui.widgets.constants`](#desktopuiwidgetsconstants) | 0 | 0 |
| [`desktop.ui.widgets.cursor`](#desktopuiwidgetscursor) | 0 | 1 |
| [`desktop.ui.widgets.frames`](#desktopuiwidgetsframes) | 4 | 12 |
| [`desktop.ui.widgets.header`](#desktopuiwidgetsheader) | 2 | 4 |
| [`desktop.ui.widgets.help`](#desktopuiwidgetshelp) | 1 | 1 |
| [`desktop.ui.widgets.indicators`](#desktopuiwidgetsindicators) | 4 | 27 |
| [`desktop.ui.widgets.stack`](#desktopuiwidgetsstack) | 1 | 3 |
| [`desktop.ui.widgets.text`](#desktopuiwidgetstext) | 1 | 6 |
| [`desktop.ui.window_size`](#desktopuiwindow_size) | 0 | 3 |
| [`desktop.ui.wrap_row`](#desktopuiwrap_row) | 1 | 12 |
| [`desktop.utils.files`](#desktoputilsfiles) | 0 | 36 |
| [`desktop.utils.icon`](#desktoputilsicon) | 0 | 3 |
| [`desktop.utils.image_rotate`](#desktoputilsimage_rotate) | 0 | 1 |
| [`desktop.utils.image_scaling`](#desktoputilsimage_scaling) | 0 | 1 |
| [`desktop.worker`](#desktopworker) | 0 | 1 |
| [`desktop.workers.aggregate_ingest_worker`](#desktopworkersaggregate_ingest_worker) | 1 | 2 |
| [`desktop.workers.copy_source_worker`](#desktopworkerscopy_source_worker) | 2 | 5 |
| [`desktop.workers.data_package_worker`](#desktopworkersdata_package_worker) | 3 | 8 |
| [`desktop.workers.hash_worker`](#desktopworkershash_worker) | 1 | 2 |
| [`desktop.workers.image_list_worker`](#desktopworkersimage_list_worker) | 1 | 3 |
| [`desktop.workers.imposition_compose_host`](#desktopworkersimposition_compose_host) | 1 | 5 |
| [`desktop.workers.imposition_page_thumb_worker`](#desktopworkersimposition_page_thumb_worker) | 1 | 3 |
| [`desktop.workers.imposition_worker`](#desktopworkersimposition_worker) | 2 | 5 |
| [`desktop.workers.pdf_render_service.api`](#desktopworkerspdf_render_serviceapi) | 0 | 6 |
| [`desktop.workers.pdf_render_service.constants`](#desktopworkerspdf_render_serviceconstants) | 0 | 0 |
| [`desktop.workers.pdf_render_service.pool`](#desktopworkerspdf_render_servicepool) | 0 | 5 |
| [`desktop.workers.preview_worker.compose`](#desktopworkerspreview_workercompose) | 0 | 3 |
| [`desktop.workers.preview_worker.constants`](#desktopworkerspreview_workerconstants) | 0 | 0 |
| [`desktop.workers.preview_worker.doc_cache`](#desktopworkerspreview_workerdoc_cache) | 0 | 1 |
| [`desktop.workers.preview_worker.fonts`](#desktopworkerspreview_workerfonts) | 0 | 2 |
| [`desktop.workers.preview_worker.print_page`](#desktopworkerspreview_workerprint_page) | 0 | 2 |
| [`desktop.workers.preview_worker.worker`](#desktopworkerspreview_workerworker) | 1 | 3 |
| [`desktop.workers.rembg_live_worker`](#desktopworkersrembg_live_worker) | 1 | 3 |
| [`desktop.workers.rembg_transparent_worker`](#desktopworkersrembg_transparent_worker) | 1 | 3 |
| [`desktop.workers.render_lock`](#desktopworkersrender_lock) | 0 | 1 |
| [`desktop.workers.serial_jobs`](#desktopworkersserial_jobs) | 2 | 12 |
| [`desktop.workers.source_thumbnails_worker`](#desktopworkerssource_thumbnails_worker) | 1 | 4 |
| [`desktop.workers.task_rows_worker`](#desktopworkerstask_rows_worker) | 1 | 2 |
| [`desktop.workers.thumb_cache_worker`](#desktopworkersthumb_cache_worker) | 1 | 11 |
| [`desktop.workers.update_worker`](#desktopworkersupdate_worker) | 3 | 9 |
| [`desktop.workers.worker_host`](#desktopworkersworker_host) | 1 | 5 |

---

## `desktop.app`

源码：[`desktop/app.py`](../../desktop/app.py)

gujitools 桌面端主窗口：左侧导航壳层（任务管理 + 独立模块）。

### 模块常量

| 名称 | 值 |
| --- | --- |
| WINDOW_TITLE | `"古籍重製"` |
| CONTENT_MIN_WIDTH | `1080` |
| WINDOW_START_MAXIMIZED | `True` |
| STARTUP_UPDATE_CHECK_MS | `4000` |
| STARTUP_YOLO_PREWARM_MS | `1500` |

### `class MainWindow(FramelessMainWindow, WorkerHost)`

主窗口：左侧导航壳层（任务管理 + 独立模块）与详情页跳转。

2026-10-02 起，窗口中央从「列表页/详情页两页对切」升级为
:class:`desktop.shell.ModuleShell`：左边一条 qfluentwidgets
导航栏，右边页面栈。任务管理仍是首页，其余是彼此独立的工具模块
（图片提取 / 去底色 / 拼图）。

⚠️ **2026-10-15 起窗口是"无边框 + 自绘标题栏"**（基类
``qframelesswindow.FramelessMainWindow``，标题栏由
``desktop/ui/menu.py::install_title_bar`` 装配）：用户要求"菜单不要另起一行、
要跟在标题后面"，而 Windows 原生标题栏塞不进任何 Qt 控件、``QMainWindow``
自己的菜单栏又天生独占标题栏下面一整行——只能换标题栏。拖拽 / 四边缩放 /
双击最大化 / 贴边吸附仍走系统原生命中测试（库处理 ``WM_NCHITTEST`` 与
``SC_MOVE``），窗口尺寸夹紧（``apply_window_size``）与
``desktop/single_instance.py`` 的 HWND 前台切换都不受影响。

⚠️ **对外的属性名一个都没变**：``list_page`` / ``detail_page`` / ``pages``
/ ``store`` 全部转发给壳层同名成员（见下面几个 property）。自测
（``tests/selftests/_context.py``）按这些名字取页面操作控件，转发一层
既升级了布局、又不改测试契约。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `store()` | 任务存储：转发壳层（壳层与各页面各自持有引用，见 setter 的说明）。 |
| `store(value) -> None` | 整体换掉数据目录（测试/截图脚本把 store 指向临时目录时用）。 |
| `pages()` | 页面栈（``QStackedWidget``）：转发给壳层，兼容既有调用点。 |
| `list_page()` | 任务列表页：转发给壳层。 |
| `detail_page()` | 详情页实例（惰性构造）：转发给壳层。 |
| `keyPressEvent(event) -> None` | ←/→ 转发给壳层（详情页翻页）。 |
| `showEvent(event) -> None` | 上屏后装一个 expose 兜底（QTBUG-135335，仅原生 Wayland 生效）。 |
| `closeEvent(event) -> None` | 关闭窗口时让壳层收尾所有 worker 子进程与后台线程。 |

##### `store(value) -> None`

装饰器：`store.setter`

整体换掉数据目录（测试/截图脚本把 store 指向临时目录时用）。

⚠️ 赋值必须**传到壳层**，不能只改 MainWindow 自己：壳层存了一份（惰性
详情页构造时取它）、列表页存了一份、已建出来的详情页又存了一份。只改
这里的话，惰性构造的详情页会继续读**真实数据目录**——表现是"打开的是
同名任务号的另一个任务"（`tests/selftests/task/last_stage.py` 实测）：
它给 MainWindow 换 store 后打开 0001，而详情页
拿的是真实目录里的 0001，于是落到了那台机器上真正停留的步骤。

##### `detail_page()`

装饰器：`property`

详情页实例（惰性构造）：转发给壳层。

读它本身就等于声明「现在就需要详情页」，因此访问即构造——与启动期
惰性并不冲突。

##### `keyPressEvent(event) -> None`

←/→ 转发给壳层（详情页翻页）。

⚠️ 点击预览大图（QLabel 默认不收焦点）后，焦点落在**主窗口本身**，
按键只会到这里——不转发的话，用户点完图片按左右毫无反应
（用户 18:29 实测）。转发实现见 ModuleShell.keyPressEvent。

##### `showEvent(event) -> None`

上屏后装一个 expose 兜底（QTBUG-135335，仅原生 Wayland 生效）。

上游 bug：QtWayland 在窗口重新可见时发 expose 要求出新内容，而
``QWidgetRepaintManager`` 认为"尺寸没变就不用画"把请求丢掉 ⇒ 整页停在
最后一帧（输入与逻辑照常）。典型触发：图片预览弹窗盖住宿主再关掉。
兜底做法见 ``desktop/ui/expose_repaint.py``（只在"未暴露→暴露"那一刻
补一次 ``update()``，平时不多画、不会闪）。

##### `closeEvent(event) -> None`

关闭窗口时让壳层收尾所有 worker 子进程与后台线程。

壳层会把收尾分发给任务列表页、懒建的详情页与已构造的模块页；
详情页持有 worker 子进程与后台线程的引用，直接退出会让进程被强杀。
⚠️ 本窗口自己也有后台线程（「检查更新」的网络请求，见 ``ui/menu.py``）：
``self.shutdown_workers()`` 收它，与壳层那份各管各的、互不重叠。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `main() -> int` | 创建 QApplication、套用样式并显示主窗口，返回退出码。 |

#### `main() -> int`

创建 QApplication、套用样式并显示主窗口，返回退出码。

设环境变量 ``GUJI_GUI_SELFTEST=1`` 时，主窗口构造并短暂跑过事件循环后
自动退出（退出码 0）。仅供打包后冒烟使用——GUI 是 windowed 程序，没有
控制台，导入期崩溃会弹错误框并一直挂住，靠"进程还活着"根本判断不了
成败；有了这个开关就能用**退出码**判定。

---

## `desktop.components.aggregate_create_panel.constants`

源码：[`desktop/components/aggregate_create_panel/constants.py`](../../desktop/components/aggregate_create_panel/constants.py)

聚合任务创建面板的共享常量（见 :mod:`desktop.components.aggregate_create_panel`）。

### 模块常量

| 名称 | 值 |
| --- | --- |
| MEMBER_PAGE_SIZE | `10` |
| MEMBER_HEADER_HEIGHT | `38` |
| DEFAULT_START_STAGE | `"imposition"` |

---

## `desktop.components.aggregate_create_panel.panel`

源码：[`desktop/components/aggregate_create_panel/panel.py`](../../desktop/components/aggregate_create_panel/panel.py)

聚合任务创建面板主体 :class:`AggregateCreatePanel`（组合两个 Mixin）。

### `class AggregateCreatePanel(_StartStageMixin, _MembersMixin, QWidget)`

聚合任务面板：选成员 → 成员表格（排序/删除）→ 起始节点 → 流程图 → 提交。

对外只认 :attr:`submitted`（成员 / 各成员节点 / 是否带了编辑过的流程图）
与 :attr:`cancelled`；任务名称由宿主页面（创建任务页）统一收集。

## 两种用途（``inspect``）

- ``inspect=False``（默认）：**创建**聚合任务（创建任务页用）——能挑成员、
  能排序/删除、能改起始节点、底部有「创建聚合任务」。
- ``inspect=True``：**查看 / 继续编辑**一个已经建好的聚合任务（详情页 →
  「查看 / 编辑流程」二级页用，用户 2026-11-18：「进入流程入口……应当显示
  聚合任务的子任务相关信息，跟创建聚合任务时候一样」）——**成员只读**
  （改成员集合等于重建聚合任务），起始节点**可以改**（用户 2026-11-18：
  「起始节点可以切换变更，如果变更了保存流程的时候，提示起始节点丢失，
  聚合任务之前历史处理数据都丢失」⇒ 改完由宿主在保存时弹确认），行内只留
  「详情」，底部按钮行收起（保存/关闭在页面顶栏），流程画布仍可编辑。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(store, parent=None, *, inspect: bool=False, members: list[str] \| None=None, start_stage: str=DEFAULT_START_STAGE, initial_diagram=None)` | :param inspect: ``True`` = 查看已建好的聚合任务（成员/起始节点只读， |
| `current_stage() -> str` | 当前起始节点（全体成员共用；无成员时回落默认值）。 |
| `record_stage() -> str` | **落库的**起始节点（用户没改过时与 :meth:`current_stage` 相同）。 |
| `stage_changed() -> bool` | 用户是否改了起始节点（改没改决定保存时要不要弹"数据作废"确认）。 |
| `mark_stage_saved() -> None` | 起始节点已落库：把记录值追平，之后 :meth:`stage_changed` 复归 ``False``。 |
| `members() -> list[str]` | 当前成员（只读副本）。 |
| `member_stages() -> list[str]` | 各成员的节点（与 :meth:`members` 对齐；全体共用起始节点 ⇒ 值相同）。 |
| `set_members(members: list[str]) -> None` | 回填成员（自测快路径）：候选与起始节点按新成员重算。 |
| `set_start_stage(stage: str) -> None` | 设起始节点（自测/回填用）：走勾选框，信号链自然跑一遍。 |
| `current_diagram()` | 编辑器手里那张图（派生图或用户改过的版本）。 |
| `result_diagram()` | 要落盘的流程图：编辑过 = 用户那张；没动过 = ``None``（store 落派生图）。 |
| `uses_custom_flow() -> bool` | — |
| `can_submit() -> bool` | — |
| `submit() -> None` | 校验通过就发 :attr:`submitted`；成员为空先拦（聚合没有成员不成立）。 |
| `reset() -> None` | 回到刚打开的样子：成员清空、候选回到全部节点、起始节点回默认。 |

##### `__init__(store, parent=None, *, inspect: bool=False, members: list[str] | None=None, start_stage: str=DEFAULT_START_STAGE, initial_diagram=None)`

:param inspect: ``True`` = 查看已建好的聚合任务（成员/起始节点只读，
    收起底部按钮行）。见类头「两种用途」。
:param members: 初始成员（``inspect`` 时由调用方从 record 回填）。
:param start_stage: 初始起始节点（同上；不在合法清单里就回默认）。
:param initial_diagram: 初始画布内容（``inspect`` 时传**已落盘的**
    ``flow.bpmn``，用户看到的才是他上次存下的那张图；只在第一次建
    编辑器时用一次，之后换起始节点仍按派生图重建）。

##### `stage_changed() -> bool`

用户是否改了起始节点（改没改决定保存时要不要弹"数据作废"确认）。

⚠️ 判据是"与落库值比"而不是"点过没有"——用户改回原值再保存不该弹框。

##### `member_stages() -> list[str]`

各成员的节点（与 :meth:`members` 对齐；全体共用起始节点 ⇒ 值相同）。

⚠️ 形状保持"逐成员"是为了跟 store 的 ``member_stages`` 字段一致——
用户 2026-11-17 本轮改回**全体共用一个节点**，值必然一模一样。

##### `set_start_stage(stage: str) -> None`

设起始节点（自测/回填用）：走勾选框，信号链自然跑一遍。

不在候选里的节点直接忽略（它对这个成员集合不存在）——不偷偷改数据，
免得界面勾着的和实际用的不是同一个（用户点不到的东西不该被设上）。

---

## `desktop.components.aggregate_create_panel.picker`

源码：[`desktop/components/aggregate_create_panel/picker.py`](../../desktop/components/aggregate_create_panel/picker.py)

「选择子任务」弹窗内容：搜索 + 分页的勾选表格（:class:`AggregateMemberPicker`）。

### `class AggregateMemberPicker(QWidget)`

「选择子任务」弹窗的**内容**（搜索 + 分页的勾选表格；外壳由
:func:`shell_dialog` 给）。

列 = 勾选（表头只有复选框、无文字）/ 序号 / 任务名称 / 节点状态 / 创建时间，与任务管理列表同一套
观感（边框/圆角/表头/行高取 :class:`desktop.components.task_table.TaskTable`
的参数）；搜索与分页复用 ``Pagination``/``Pager``，匹配判据共用
``task_table.task_row_matches``——「过滤 → 分页 → 填表」的数据流向与
列表页一致：搜索/翻页只重画，不重新读盘。

- 候选：普通任务（聚合任务不能再嵌套聚合），按任务号**倒序**（新建的排
  最前，用户 2026-11-18：「任务列表要倒序」——刚建的任务不用翻到末页找）；
- 勾选状态记在 ``self._checked``：**翻页 / 搜索 / 换每页条数都不会丢**；
- ``checked_ids()`` 按**列表顺序**（任务号倒序）返回——面板端「勾掉即移除、
  新勾追加」的语义不变。

勾选列放**真 CheckBox 控件**而不是勾选型表格项：qfluent 的表格委托只
自绘复选框（``_drawCheckBox``），不处理点击切换（``editorEvent`` 未重写），
原生 toggle 矩形和自绘位置对不齐——控件是唯一点击行为确定的做法。

数据来源：调用方给**含 stages 的全量行**（``TaskRowsWorker`` 的产物，
与任务管理列表同一份数据），节点状态胶囊复用 ``task_table.StageChips``；
行缺 stages 时按空处理。⚠️ 离屏自测**不会**真弹模态：直接实例化本类、
操作 ``set_rows`` / ``set_checked`` 验证逻辑，``build_dialog()`` 只在真用时才调。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(rows: list[dict], checked_ids: list[str], parent=None)` | — |
| `set_rows(rows: list[dict]) -> None` | 整批替换候选行（后台读完/回填用）；页码回第 1 页。 |
| `set_checked(task_id: str, checked: bool) -> None` | 程序化勾选/取消（自测与回填用；与手点同一入口）。 |
| `checked_ids() -> list[str]` | 勾选中的任务号，按**列表顺序**（任务号倒序，最新的在前）。 |
| `build_dialog(parent=None)` | 把本面板装进外壳（真用时才调；自测直接操作面板本身）。 |

##### `build_dialog(parent=None)`

把本面板装进外壳（真用时才调；自测直接操作面板本身）。

``resizable=True``（用户 2026-11-18）：「选择子任务弹窗要显示窗口功能，
放大缩小」——标题栏出现最小化/最大化按钮，也能拖边拉伸。默认尺寸
1040×720 只是**开窗**尺寸，最小尺寸由外壳按 3/4 兜底。

---

## `desktop.components.box_kinds`

源码：[`desktop/components/box_kinds.py`](../../desktop/components/box_kinds.py)

框「类型」人工干预的共享交互流——任务流程第二步与独立检测页的唯一实现。

三条约定的落点（用户 2026-09-29 定）：

1. **删除不影响其他框的类型**：类型存在**槽位**里，不是"还剩几个框"推出来的；
2. **左右只在"双框页"上由框的中心位置决定**（``utils.box_geometry``），拖动跨过
   中线自动换边；**单框页**（只检出一侧——含「整幅」页，它同样只有一个框）
   由**用户指定**（存 ``boxes.json`` 的 ``side``）：单框页的中心压在中线上，
   位置判定没有意义（用户 2026-10-17）；
3. **整幅是显式类型**：用户选了就一直是整幅；整幅与半幅互斥、一页只能一个框，
   切整幅时若有其他框，**先问再删，绝不静默删框**。

这套"怎么问用户"此前在 ``pages/taskdetail/detect.py`` 与
``modules/detect/page.py`` 各写一份（靠注释约束同步），现在收进本类：
结果计算全部委托 ``utils.box_geometry`` 的纯函数，本类只管**交互顺序与文案**。

⚠️ **本模块不含任何 Qt**：确认框通过宿主的 :meth:`BoxKindHost.box_confirm`
回调弹（任务流程用 ``Dialog``、独立页用 ``MessageBox``——两侧各自的延迟导入
与自测替身机制因此原样保留）。宿主协议见 :class:`BoxKindHost`。

### 模块常量

| 名称 | 值 |
| --- | --- |
| SIDE_KEEP | `"keep"` |

### `class BoxKindHost`

宿主协议（仅说明用；两侧以同名词缀 ``box_`` 前缀实现，避免撞名）。

- ``box_viewer()``：预览控件——需要 ``box_kinds()`` / ``selected_index()``
  / ``select_box(i)``；
- ``box_toast(kind, title, content)``：提示出口（任务流程是 ``_toast``、
  独立页是 ``toast``，语义相同）；
- ``box_raw_slots(path_text)``：该页**槽位**表示（保留 null，形态在槽数里）；
- ``box_page_is_full(path_text)``：当前页是否整幅形态（半幅页上点左/右
  只解释规则不给切换）；
- ``box_page_half_candidate(path_text)``：当前页是否**够「半幅」**——这页只有
  一个宽到横跨整页的框（判据 :func:`utils.book_layout.is_single_wide_box`，
  **页级**，不要求整本书是单栏书）。为真时左右**可指定**（中心压在中线上，
  位置判定没有意义）；
- ``box_image_size(path_text)``：原始像素 ``(w, h)``，取不到给 ``None``；
- ``box_commit(path_text, slots, select_box=None, side=SIDE_KEEP)``：落库 +
  重画——任务流程写 ``boxes.json`` + 内存缓存，独立页写内存表，各自实现。
  ``side`` 语义：``"left"``/``"right"`` 写入指定、``None`` 清除、
  ``"keep"``（默认）不动；
- ``box_confirm(title, body, yes_text, cancel_text) -> bool``：确认框；
- ``box_resync_kind(index)``：**按现值回填面板高亮**。类型操作结束时必调：
  有些点击是"无操作"的（普通半幅页点另一侧、整幅声明被取消），而分段控件
  在按下那一刻就把滑块移过去了——不回填就会停在"看起来切了、其实没切"的
  位置，用户再点一次才发现（用户 2026-10-17 报"切换有问题"）；
- ``box_current_path_text()``：当前页路径（没有页时给空串）。

### `class BoxKindEditor`

共享交互器：类型切换 / 选框 / 整幅互斥确认 / 删框。

无状态（每次操作从宿主取现值），可安全地按需构造：
``BoxKindEditor(self).make_full(path, index)``。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(host: Any) -> None` | — |
| `set_kind(path_text: str, index: int, kind: str) -> None` | 面板里点了「左框 / 右框 / 半幅 / 整幅」。 |
| `clear_side(path_text: str, index: int) -> None` | 点「半幅」：摊成半幅 **2 槽** + 清除「用户指定的左右」。 |
| `select_box_of_kind(kind: str) -> None` | 没有选中框时，点类型＝选中该类框；该类型不存在则提示。 |
| `make_full(path_text: str, index: int) -> None` | 把第 index 个框设为「整幅」（整幅与半幅互斥、一页只能一个框）。 |
| `make_half(path_text: str, index: int, kind: str) -> None` | 点「左框」/「右框」：把第 index 个框**直接**摆到那一侧。 |
| `delete_selected() -> None` | 删除当前选中的版框（与 Delete 键同一条路径）。 |

##### `set_kind(path_text: str, index: int, kind: str) -> None`

面板里点了「左框 / 右框 / 半幅 / 整幅」。

没选中框时按用户要求 6 处理：**点类型即选中该类型的框**；选中了框
则切换它的类型（整幅要过互斥检查）。

⚠️ **点哪段就是哪段**（用户 2026-10-17 第五轮：「四个按钮自由切换，
直接改这张图的类型就行」）——不再按"当前是整幅页 / 半幅页"分两条路：

- 「左框」「右框」：**单框页**（含当前是「整幅」的页）直接摆到该侧并
  记下 ``side``；**双框页**左右由中心位置决定，点另一侧没有可写的东西
  （把一侧"改成另一侧"等于交换两栏，不是标注）；
- 「半幅」：摊成半幅 **2 槽** + 清除 ``side``（旧实现只清 ``side`` 不动
  槽数——从「整幅」点它就是空操作，用户 2026-10-17 报）；
- 「整幅」：单槽 + 互斥确认（见 :meth:`make_full`）。

⚠️ 这三类点击都**不弹提示**（用户 2026-10-17）——结果直接体现在框的
颜色/名称与面板高亮上。

⚠️ 落账后**一律回填面板**（``box_resync_kind``）：分段控件在按下那一
刻就把滑块移到被点的段，而"普通半幅页点另一侧"这类点击本来就没有可
写的东西——不回填就会停在假位置上（看起来切了，其实没切）。

##### `clear_side(path_text: str, index: int) -> None`

点「半幅」：摊成半幅 **2 槽** + 清除「用户指定的左右」。

⚠️ **静默**（用户 2026-10-17：指定左/右/半幅都不需要提示）：点类型
本身就是即时生效的操作，结果直接反映在框的颜色/名称与面板高亮上，
再弹一条"已指定"只是噪音。

⚠️⚠️ **「整幅」页上点它也必须真的离开整幅**（用户 2026-10-17 报
「当前是整幅，直接点半幅没有效果」）：整幅页是 **1 槽**，只清 ``side``
不动槽数，形态还是整幅 ⇒ 看着什么都没发生。这里先按中心位置把它摊成
半幅 2 槽（``set_box_half``）再清指定——「半幅」就是"半幅 2 槽且没有
人工指定"。

⚠️ 只有**单框页**才有可清除的指定：双框页的左右由位置决定，没有
``side`` 可清（点了就当无操作，但必须回填面板）。

##### `make_half(path_text: str, index: int, kind: str) -> None`

点「左框」/「右框」：把第 index 个框**直接**摆到那一侧。

⚠️ 按**框的个数**分两种情况（用户 2026-10-17 第三/四/五轮修正）：

- **单框页**（古籍最常见：只检出一侧，另一槽为空）→ **用户说了算**：
  把框摆到指定槽位并记下显式左右（``boxes.json`` 的 ``side``）。
  ⚠️ 这一条**与当前形态无关**——「整幅」页同样只有一个框，所以从
  「整幅」点「左框/右框」也必须**一步**到位（旧实现走"整幅→半幅"那条
  按**中心位置**落槽的分支，而整页框的中心恰好压在中线上 ⇒ 恒落右槽，
  用户点「左框」却得到「右框/半幅」，得再点一次——用户 2026-10-17 报）；
- **双框页**（一页真有左右两页）→ 左右由**中心位置**决定，点另一侧
  没有可写的东西（把一侧"改成另一侧"等于交换两栏，不是标注）。

⚠️ 两条路都**静默**（用户 2026-10-17：「指定左框/右框/半幅不需要提示」）：
框的颜色与名称、面板高亮本身就是结果，弹提示只是噪音。
⚠️ 无论哪条路都要**回填面板**：滑块在按下时已被移过去，不回填就停在
假位置（看着切了、其实没切）。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `manual_hint_text(*, has_boxes: bool, manual: bool=False) -> str` | 预览**顶部红框提示**的一句话（用户 2026-11-12，"检测版框"两步共用）。 |

#### `manual_hint_text(*, has_boxes: bool, manual: bool=False) -> str`

预览**顶部红框提示**的一句话（用户 2026-11-12，"检测版框"两步共用）。

为什么要有这条：拖动/缩放/空白处手绘、右上「选中框类型」这些能力此前只
藏在面板 tooltip 与帮助文档里，用户不知道能手动改，于是把不满意的检测结果
直接往下一步送。提示条常驻在画布顶部（可关掉），文案按当前情况分岔：

- 有框："改位置/尺寸/手绘新框 + 去右栏改类型"；
- 无框：先告诉用户**手画一个**（比"去点一次批量检测"快得多，很多页模型本来
  就检不出），并点名底部那颗「检测版框」主按钮（2026-11-16 起面板上不再
  有「检测本页」，单页检测只剩"自己画"这一条快路）；
- ``manual=True``（人工标注方式，用户 2026-11-16）：这页的框全靠用户画，
  无框时**不能**再让人去点「检测版框」（自动识别的入口，这个方式下压根
  不显示）。

⚠️ 本函数是文案**唯一实现**：任务流程第二步与独立「检测版框」页都调它，
别在两边各写一份（改一处忘另一处，正是这条提示要避免的那类问题）。
⚠️ **一句一行放得下**（画布宽约 600px 时 13px 字号 ≈ 40 个中文字）：折成
两行且第二行只剩几个字很难看，所以宁可少说两句也别写长。

---

## `desktop.components.bpmn_editor.constants`

源码：[`desktop/components/bpmn_editor/constants.py`](../../desktop/components/bpmn_editor/constants.py)

BPMN 编辑控件的共享常量与几何辅助（见 :mod:`desktop.components.bpmn_editor`）。

### 模块常量

| 名称 | 值 |
| --- | --- |
| PORT_RADIUS | `5.0` |
| PORT_HIT | `14.0` |
| DRAG_THRESHOLD | `3.0` |
| EDGE_HIT | `9.0` |
| NEW_NODE_GAP | `40.0` |
| PLACE_TRIES | `8` |

---

## `desktop.components.bpmn_editor.editor`

源码：[`desktop/components/bpmn_editor/editor.py`](../../desktop/components/bpmn_editor/editor.py)

BPMN 流程图**编辑控件**：拖节点、连边、改名、增删。

## 设计要点

- **改的是同一份 :class:`FlowDiagram`**（页面看到的图 = 文件里的图），保存
  即写回 ``.bpmn``。没有"界面模型"与"文件模型"两份东西。
- **拖节点只改坐标**，不动连线语义——拖拽是排版操作。连线折点若文件里
  有，拖动后**清掉重算**（旧折点会指向老地方，线会歪）。挂在节点上的
  **文字注释跟着节点一起走**（用户 2026-10-08：注释是写在节点旁的说明，
  节点挪了而注释留在原地，虚线会横穿整张图）。
- **注释也能单独拖**（用户 2026-10-08）：注释是图上的内容，位置该由用户说了算；
  拖它只改坐标，**挂接关系不变**（虚线依旧连回原来那个节点）。
- **连线只有一条主路**：每个节点有上下左右**四个中线连接点**（悬停/
  选中时显示），按住任一个拖到目标节点即连上；起止两端的连接点按两
  节点相对方位**自动匹配**（横向主导走左右、纵向主导走上下）。
  ⚠️ 工具栏的「连线」按钮已撤（用户 2026-11-17：拖连接点就够，
  按钮是多余的）；画布内部的连线模式（:meth:`set_link_mode`）保留，
  供程序化驱动与测试用。
- **「是否拼版」网关不是可自由增删的组件**（用户 2026-10-08）：它依附
  「图片拼版」那一步，只能随模板文件来——面板与工具栏都**没有**"添加判断"
  入口（用户原话："其实根本就没有判断这个组件"）。删掉「图片拼版」时它
  跟着删（判据在 :func:`desktop.steps.ports.orphaned_gateway_ids`）；
  反方向不成立——「图片拼版」可以没有网关。
- **节点与连线各有一套选中**，互斥；选中后工具栏的「删除」才可用。
  这条是硬需求：之前只有"点一下变个色"，用户不知道选中能干什么。
  改名走**双击节点**（工具栏「重命名」按钮已撤，用户 2026-11-17）。
- 所有鼠标/键盘事件 ``try/except``（控件在弹窗里，一次未捕获异常会连用户
  编好的图一起丢）。

⚠️ 编辑结果落在 :meth:`diagram` 返回的那份图上（原地改），由宿主调
:meth:`save_to` 落盘。

⚠️ 2026-11-22 起按职责拆成子包：常量/几何 ``constants``、宿主类型面
``_host``、交互与绘制 ``interaction``、对话框 ``dialogs``、主体 ``editor``。
本 ``__init__`` 只做重导出——既有 ``from desktop.components.bpmn_editor
import X`` 全部不变，子模块之间不要反过来导入本包（会形成循环）。

### `class BpmnEditor(_DialogMixin, _InteractionMixin, BpmnView)`

可编辑的 BPMN 视图（继承 :class:`BpmnView` 的渲染，加交互）。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(diagram: FlowDiagram \| None=None, parent=None, *, name_source: FlowDiagram \| None=None)` | :param name_source: 给**新加节点**取名字时参考的另一张图（通常是默认 |
| `set_diagram(diagram: FlowDiagram) -> None` | — |
| `set_selected(node_id: str \| None) -> None` | 选中节点。 |
| `set_selected_flow(flow_id: str \| None) -> None` | 选中连线（同样互斥，见 :meth:`set_selected`）。 |
| `set_canvas_floor(width: float, height: float) -> None` | 给画布一个"至少这么大"的下限。 |
| `link_mode() -> bool` | — |
| `set_link_mode(enabled: bool) -> None` | 开/关「点两下连线」模式（开时禁用拖拽，避免两种手势打架）。 |
| `add_node(kind: str=KIND_TASK, name: str='新步骤', stage: str \| None=None, at: tuple[float, float] \| None=None, connect_from: str \| None=None) -> str` | 加一个节点，返回它的 id。 |
| `add_step(token: str, at: tuple[float, float] \| None=None, connect_from: str \| None=None) -> str \| None` | 按**步骤 key**加节点（固定节点面板拖放的入口）。 |
| `rename_node(node_id: str, name: str) -> None` | 改节点名（就地换 dataclass：frozen，只能重建）。 |
| `rename_flow(flow_id: str, label: str) -> None` | 改连线上的文字（如网关分支的「否」）。 |
| `remove_node(node_id: str) -> None` | 删节点：连到它的线一起删（悬空连线会让渲染与解析都出错）。 |
| `remove_flow(flow_id: str) -> None` | — |
| `remove_selected() -> bool` | 删掉当前选中的（连线优先）。删到了返回 ``True``。 |
| `rename_selected(name: str) -> bool` | 给选中的（连线优先）改名。改到了返回 ``True``。 |
| `connect(source: str, target: str, label: str='') -> str \| None` | 连一条边；自连/重复/悬空都拒绝（返回 ``None``）。 |
| `save_to(path: Path \| str) -> Path` | 把当前图写回 ``.bpmn`` 文件（原子写）。 |
| `auto_layout() -> None` | 整图**自动排版**（:meth:`FlowDiagram.relayout`）。 |

##### `__init__(diagram: FlowDiagram | None=None, parent=None, *, name_source: FlowDiagram | None=None)`

:param name_source: 给**新加节点**取名字时参考的另一张图（通常是默认
    模板）。用户在模板里把 ``print`` 那格叫「PDF排版」，新加的节点就该
    沿用这个叫法——凭空起名会与结束事件撞名。

##### `set_selected(node_id: str | None) -> None`

选中节点。

⚠️ 节点与连线**互斥**：选中一个就清掉另一个。不互斥的话界面上会出现
"两个东西都高亮"，而「删除」只能删一个——用户按下去删错了才发现。
这里用 ``super()`` 直接改状态，避免两个 setter 互相递归。

##### `set_canvas_floor(width: float, height: float) -> None`

给画布一个"至少这么大"的下限。

⚠️ 为什么需要：编辑时得**有地方放节点**。只按内容尺寸给大小的话，
图很小时控件就只有一小条，用户想把节点拖到旁边都拖不出去（鼠标一出
控件就从滚动区走了）。宿主把它设成视口尺寸，画布就总是铺满可见区。

##### `add_node(kind: str=KIND_TASK, name: str='新步骤', stage: str | None=None, at: tuple[float, float] | None=None, connect_from: str | None=None) -> str`

加一个节点，返回它的 id。

:param at: 画布坐标（**像素**，控件坐标）——从面板拖放的落点走这里，
    节点以该点为中心。不给就用 :meth:`_free_slot` 自动找空位。
:param connect_from: 加完顺手连一条 ``connect_from → 新节点``
    （拖放时若正选中着某节点，就等于"接在它后面"）。

##### `add_step(token: str, at: tuple[float, float] | None=None, connect_from: str | None=None) -> str | None`

按**步骤 key**加节点（固定节点面板拖放的入口）。

⚠️ **只认步骤 key**：网关（「是否拼版」）不再是可拖的条目——它依附
「图片拼版」那一步、只能随模板文件来（见模块文档）。认不出的 token
一律返回 ``None``，不凭空造节点。

##### `rename_node(node_id: str, name: str) -> None`

改节点名（就地换 dataclass：frozen，只能重建）。

⚠️ **改名不断绑**：阶段身份是节点的属性（落盘在 ``guji:stage``，见
:meth:`FlowDiagram.to_xml`），名字只是显示标签——**兼**给外部工具
（bpmn.io，不写扩展属性）做绑定提示。规则：

- 新名字能认出阶段 ⇒ 换绑到那个阶段（"改名切换步骤类型"，有意保留）；
- 新名字认不出 ⇒ **保留原阶段**，只改显示（以前这里直接置空，于是
  「图片去底色」改成「AI 抠图」就接不回任何阶段，整张图被判"坏图"
  而回落默认流程——用户只是改了个标签，流程却被换掉了）；
- 本来就没阶段的节点 ⇒ 仍是 None（改名不许**凭空**接上阶段，
  否则随手一改就多出一个运行步骤）。

要解绑（留着节点但不跑）请删节点——改名不提供这条路，省得一次手滑
把运行中的步骤改成灰节点还找不到原因。

##### `remove_selected() -> bool`

删掉当前选中的（连线优先）。删到了返回 ``True``。

⚠️ 节点**成对删**（用户 2026-10-06）：「上传 PDF」与「提取图片」必须
成对存在，Delete 键与工具栏「删除」是**同一个动作**的两条入口——
只在 :meth:`ask_delete_selected` 里做联动，键盘删就会漏（表现为
"按 Delete 删掉提取图片，源 PDF 还在那儿，界面照样催上传 PDF"）。
联动判据统一走 :func:`ports.paired_node_for_stage`。
⚠️ 附在它后面的**结束事件**也跟着删（用户 2026-10-07）：删掉
「PDF排版」后「生成PDF」一条入线不剩，留着就是误导——判据走
:func:`ports.orphaned_end_event_ids`。
⚠️ 依附它的**「是否拼版」网关**也跟着删（用户 2026-10-08）：网关不是
独立组件，只服务于「图片拼版」——判据走
:func:`ports.orphaned_gateway_ids`。

##### `auto_layout() -> None`

整图**自动排版**（:meth:`FlowDiagram.relayout`）。

分层铺开 + 连线按新坐标现算（连接点自动匹配）。⚠️ 入口是工具栏按钮
而不是鼠标事件——Qt 槽函数里没 catch 的话异常只进终端，用户看到的
就是"点了没反应"（与鼠标事件同一条教训），所以这里自己兜住。

---

## `desktop.components.bpmn_editor_panel`

源码：[`desktop/components/bpmn_editor_panel.py`](../../desktop/components/bpmn_editor_panel.py)

BPMN **编辑器面板**：工具栏 + 可滚动画布 + 选中状态行。

## 为什么单独一个控件

用户 2026-10-05 的反馈：

> 流程编辑现在还无法做到编辑流程，元素添加，选择，两个任务关联等

根因是 :class:`~desktop.components.bpmn_editor.BpmnEditor` **只有画布**——
``ask_add_node`` / ``ask_delete_selected`` 这些动作早就写好了，但**没有任何
按钮去调它们**（死代码）。本模块把"动作"摆成看得见的按钮：

==========================  ==========================================
添加步骤                      点方块直接选一个步骤接上流程（能被运行时认出来）
删除                          删选中的节点或连线
自动排版                      整图分层铺开，连线按新坐标重算
恢复默认                      整图回到默认模板（给了 reset_factory 才有）
==========================  ==========================================

⚠️ **「连线」「重命名」按钮已撤**（用户 2026-11-17：连线拖节点边上的
圆点就够、改名**双击节点**就行，按钮是多余的）。选中连线后仍可「删除」。

⚠️ **没有「添加判断」**（用户 2026-10-08）：

> 其实根本就没有判断这个组件，只有「是否拼版」这个特殊的判断组件，
> 也就是说是否拼版依附拼版，因此删除左侧的判断 gateway、顶部的添加判断按钮

图上那个网关是「图片拼版」的附属图形（是否拼版是那一步的属性），只能随
模板文件来；删掉「图片拼版」时它跟着删
（:func:`desktop.steps.ports.orphaned_gateway_ids`）。

画布外面套滚动区，并把画布的**下限**跟着视口走（否则图很小时没地方拖节点）。

⚠️ 本控件不做落盘：宿主拿 :meth:`diagram` 交给 store 写 ``flow.bpmn``。

### 模块常量

| 名称 | 值 |
| --- | --- |
| MIN_CANVAS_HEIGHT | `320` |

### `class BpmnEditorPanel(QWidget)`

工具栏 + 画布 的组合控件。

:param editable: ``False`` = 只读（不建工具栏，画布换成
    :class:`~desktop.components.bpmn_view.BpmnView`）。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(diagram: FlowDiagram, parent=None, *, editable: bool=True, reset_factory=None, scroll: bool=True)` | :param reset_factory: 无参可调用，返回一张"默认流程"的**新图**。给了就 |
| `diagram() -> FlowDiagram` | — |
| `canvas()` | — |
| `editor() -> BpmnEditor \| None` | — |
| `eventFilter(obj, event)` | 视口尺寸变了就同步画布下限（否则缩窗口后没地方拖节点）。 |
| `showEvent(event) -> None` | Qt 事件覆写：显示时刷新状态。 |

##### `__init__(diagram: FlowDiagram, parent=None, *, editable: bool=True, reset_factory=None, scroll: bool=True)`

:param reset_factory: 无参可调用，返回一张"默认流程"的**新图**。给了就
    在工具栏右侧出「恢复默认」——用户把节点删光了也能一键回到起点
    （用户 2026-10-05："他可能有些节点不需要，删了就行了，**可以恢复**"）。
    不给就没有这个按钮（详情页看流程时不需要）。
:param scroll: ``True`` = 画布自带滚动条（详情页 / 流程弹窗那种"固定高
    的窗体里看图"）；``False`` = **画布整张铺开、高度跟着内容走**，滚动
    交给外层页面（用户 2026-11-18："创建任务页面 y 轴也可以显示滚轮，
    因此底部画布不需要滚轮，直接完整展示就行"）。

---

## `desktop.components.bpmn_palette`

源码：[`desktop/components/bpmn_palette.py`](../../desktop/components/bpmn_palette.py)

BPMN **固定步骤表**：「添加步骤」的候选名单与命名规则。

用户 2026-10-05 的口径：

> 编辑呢，我希望能够有 BPMN.js 那种（bpmn.io）可以编辑的节点。或许我们不需要
> 那么多节点，**我们的节点是固定的**，拖拖拽拽就行了。

所以这里**不提供"任意节点类型"**：条目就是本工具认识的步骤
（提取图片 / 检测版框 / 图片去底色 / PDF 排版 / 图片拼版）。
「添加步骤」弹窗（:meth:`BpmnEditor.ask_add_node`）的方块直接照这份表摆。

⚠️ **没有「判断」这一项**（用户 2026-10-08）：

> 其实根本就没有判断这个组件，只有「是否拼版」这个特殊的判断组件，
> 也就是说是否拼版依附拼版，因此删除左侧的判断 gateway、顶部的添加判断按钮

图上那个排他网关是「图片拼版」的**附属图形**（它问的问题只对那一步成立），
不是可自由增删的独立组件——它只能随模板文件来，删掉「图片拼版」时跟着删
（:func:`desktop.steps.ports.orphaned_gateway_ids`）。

## 命名规则

节点名**沿用流程图里已有的叫法**：``print`` 那格在默认模板里叫「PDF排版」
（与 :attr:`StepSpec.stage_title` 一致），再加一个就叫「PDF排版」——
不要凭空长出一个新名字，更别和结束事件「生成PDF」重名。

## 历史

⚠️ 原来的拖拽面板（``NodePalette``，摆在画布左侧）已撤（用户 2026-11-17：
"左側這塊區域不需要了"）——加步骤统一走工具栏「添加步骤」的方块弹窗，
拖放 MIME（``NODE_MIME``）随之删除。本模块保留为**步骤表 + 命名规则**。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `palette_steps() -> list[str]` | **步骤 key** 名单（顺序 = 静态步骤表：主链 + 可选节点）。 |
| `step_stage(step: str) -> str \| None` | 步骤 key → 拿它当节点名时要写的**运行阶段**。 |
| `palette_name(step: str, *diagrams) -> str` | 这一格该叫什么名字。 |
| `is_optional_step(step: str) -> bool` | — |

#### `step_stage(step: str) -> str | None`

步骤 key → 拿它当节点名时要写的**运行阶段**。

``detect`` 那一格下挂着两个阶段（``detect`` 与 ``detect_submit``），这里取
**同名那个**（``detect``）——它就是这一格的代表。

#### `palette_name(step: str, *diagrams) -> str`

这一格该叫什么名字。

优先沿用**已有流程图**里的叫法（用户的词汇），其次 ``ports.stage_label``。
⚠️ 一定要沿用：``print`` 那格现在正式叫「PDF排版」，若另起一个
「生成PDF」，加进去就会与**结束事件**同名（渲染与自检都会炸）。

---

## `desktop.components.bpmn_view`

源码：[`desktop/components/bpmn_view.py`](../../desktop/components/bpmn_view.py)

BPMN 流程图**渲染控件**：照着 :class:`FlowDiagram` 画出标准的 BPMN 图形。

## 与旧 ``flow_view.FlowView`` 的关系

``FlowView`` 画的是**运行语义模型**（``FlowDefinition``：阶段序列 + 端口边），
坐标自己算、图形只有"矩形 + 圆"两种。它服务于「步骤条/流程示意」那套旧口径。

本控件画的是**文件本身**（``FlowDiagram``：节点类型 + DI 坐标 + 折点），
所以：用 bpmn.io 画的图，进这里长得**一模一样**——网关是菱形、结束事件是
双圈、连线走文件里存的折点。

两者并存不冲突：旧页面继续用 ``FlowView``（自测覆盖着），新入口用本控件。

## 图形规格（对齐 BPMN 2.0 惯例）

===================  =========================================
``startEvent``       细边圆
``endEvent``         粗边双圈
``…Gateway``         菱形（排他画 ✕、并行画 ＋）
``task``             圆角矩形
其余未知类型          圆角矩形（保底显示，不崩）
===================  =========================================

⚠️ 控件**只读渲染**（编辑在 :class:`~desktop.components.bpmn_editor.BpmnEditor`）。
⚠️ 绘制期**不对 QPointF 做 sip 运算**（PySide6 6.11 会 access violation，
   见 ``flow_view`` 里同款注释）——全程只用 ``x()``/``y()``。

### 模块常量

| 名称 | 值 |
| --- | --- |
| CORNER | `10.0` |
| ARROW | `9.0` |
| EDGE_WIDTH | `1.6` |
| EVENT_BORDER | `1.6` |
| END_EVENT_BORDER | `3.0` |
| LABEL_GAP | `5.0` |
| SELECTED_EDGE_WIDTH | `3.4` |
| ORIGIN_PAD | `24.0` |
| EDGE_COLOR | `"#9AA2AE"` |
| INK | `"#1F2328"` |
| FAINT | `"#6B7280"` |
| GATEWAY_COLOR | `"#0F6CBD"` |
| NOTE_COLOR | `"#98A2B3"` |

### `class BpmnView(QWidget)`

只读的 BPMN 流程图视图（按文件坐标渲染）。

坐标直接用 ``dc:Bounds`` 的用户单位（1 单位 ≈ 1px），不缩放——与 bpmn.io
一致，用户在哪画的、这里就在哪显示。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(diagram: FlowDiagram \| None=None, parent=None)` | — |
| `set_diagram(diagram: FlowDiagram) -> None` | 换图（新图坐标来自它自己的文件，不沿用旧坐标）。 |
| `diagram() -> FlowDiagram` | — |
| `set_selected(node_id: str \| None) -> None` | — |
| `selected() -> str \| None` | — |
| `set_selected_flow(flow_id: str \| None) -> None` | 选中一条**连线**（与选中节点互斥：调用方负责清另一边）。 |
| `selected_flow() -> str \| None` | — |
| `content_size() -> tuple[float, float]` | 内容尺寸（含留白）：**控件坐标**下的包围盒右/下边界 + 留白。 |
| `sizeHint()` | Qt 覆写：建议尺寸。 |
| `minimumSizeHint()` | Qt 覆写：最小建议尺寸。 |
| `rect_of(node_id: str) -> QRectF` | 节点的绘制矩形（文件坐标 + 偏移）。 |
| `node_at(point: QPointF) -> str \| None` | 命中测试：从**后往前**找（后画的在上层，符合视觉直觉）。 |
| `note_at(point: QPointF) -> str \| None` | 命中测试：点到哪条**文字注释**上（同样从后往前找）。 |
| `wheelEvent(event) -> None` | 滚轮**交给外层的滚动容器**（画布自身不缩放、不消耗滚轮）。 |
| `mouseMoveEvent(event) -> None` | Qt 事件覆写：移动（拖拽 / 缩放中的实时更新）。 |
| `mousePressEvent(event) -> None` | Qt 事件覆写：按下（选中 / 开始拖拽或绘制）。 |
| `paintEvent(_event) -> None` | Qt 事件覆写：自绘控件外观（本项目控件不走样式表）。 |
| `note_rect_of(note_id: str) -> QRectF` | 注释框的绘制矩形（文件坐标 + 偏移）。 |

##### `content_size() -> tuple[float, float]`

内容尺寸（含留白）：**控件坐标**下的包围盒右/下边界 + 留白。

与固定原点配套：拖动节点只在右/下扩内容，尺寸只增不减（删节点后由
宿主重设下限再收缩），不会在拖动过程中反复改尺寸。

##### `note_at(point: QPointF) -> str | None`

命中测试：点到哪条**文字注释**上（同样从后往前找）。

与 :meth:`node_at` 的分工：节点画在注释**之上**（见 ``paintEvent`` 的
绘制顺序），所以调用方要**先问节点、再问注释**——重叠处点到的该是
看得见的那一个。

##### `wheelEvent(event) -> None`

滚轮**交给外层的滚动容器**（画布自身不缩放、不消耗滚轮）。

为什么自己转发（2026-12-20）：创建任务页的画布是"整张铺开、外层页面
滚动"的（``BpmnEditorPanel(scroll=False)``），而流程弹窗/流程页里画布
外面又是 ``QScrollArea``。画布本身没有任何滚轮行为，一旦某条事件链上
没人接（焦点/嵌套布局/平台差异），用户就会看到"图超出范围却怎么滚
都动不了"。这里显式找到最近的 ``QAbstractScrollArea`` 并滚它：

- 纵向滚不动（已经到底 / 页面根本不需要纵向滚动）时改滚横向
  ——横向超宽的流程图用普通滚轮也能看全，不必去够底部的滚动条；
- ``Shift+滚轮`` 统一走横向（与常见编辑器一致）；
- 两个方向都滚不动才把事件放回给祖先，不吞事件。

---

## `desktop.components.common.safecomponents`

源码：[`desktop/components/common/safecomponents.py`](../../desktop/components/common/safecomponents.py)

File: safecomponents.py
修复 QFluentWidgets SpinBox / LineEdit 悬浮滚轮直接修改数值、hover自动抢焦点问题
规则：只有控件获得焦点后，滚轮才响应；无焦点时滚轮透传给外层滚动区域

### 模块常量

| 名称 | 值 |
| --- | --- |
| _SPIN_TEXT_SAMPLE | `"0000.0 mm"` |

### `class SafeLineEdit(QLineEdit)`

普通文本输入框：悬浮不自动聚焦，无焦点时滚轮透传

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(parent=None)` | — |
| `enterEvent(event)` | Qt 事件覆写：鼠标移入时进入高亮态。 |
| `wheelEvent(event)` | Qt 事件覆写：滚轮（缩放 / 滚动）。 |

### `class SafeSpinBox(SpinBox)`

QFluentWidgets 整数SpinBox，修复悬浮滚轮修改数值

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(parent=None)` | — |
| `wheelEvent(event)` | Qt 事件覆写：滚轮（缩放 / 滚动）。 |

### `class SafeDoubleSpinBox(DoubleSpinBox)`

QFluentWidgets 浮点数SpinBox（用于带 mm 单位边距控件）

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(parent=None)` | — |
| `wheelEvent(event)` | Qt 事件覆写：滚轮（缩放 / 滚动）。 |

### `class SafeCompactSpinBox(CompactSpinBox)`

QFluentWidgets 紧凑版整数SpinBox

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(parent=None)` | — |
| `wheelEvent(event)` | Qt 事件覆写：滚轮（缩放 / 滚动）。 |

### `class SafeCompactDoubleSpinBox(CompactDoubleSpinBox)`

QFluentWidgets 紧凑版浮点数SpinBox

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(parent=None)` | — |
| `wheelEvent(event)` | Qt 事件覆写：滚轮（缩放 / 滚动）。 |

### `class FluentSpinWheelFilter(QObject)`

全局事件过滤器（存量界面不想替换控件类时使用）
一次性拦截所有 fluent spinbox 无焦点滚轮事件
使用：
_filter = FluentSpinWheelFilter()
widget.installEventFilter(_filter)

#### 方法

| 方法 | 说明 |
| --- | --- |
| `eventFilter(obj, event)` | Qt 事件过滤器。 |

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `keep_spin_text_visible(spin) -> None` | 兜底：别让 fluent spin 内部的 QLineEdit 被压成 1px（值就看不见了）。 |

#### `keep_spin_text_visible(spin) -> None`

兜底：别让 fluent spin 内部的 QLineEdit 被压成 1px（值就看不见了）。

⚠️⚠️ **2026-11-21 打包版实测事故**：qfluentwidgets 的 SpinBox 把「上/下」
两个按钮放进**自己的 QHBoxLayout**（`InlineSpinBoxBase.__init__`）。PySide6
6.11 起 `QAbstractSpinBox` 按"控件已有布局"的方式排内部 QLineEdit，把它压到
**1px 宽**——值其实在（`text()` 是对的），但一个像素都不显示；界面上只剩
两个箭头，看起来像"整个界面的输入框都不显示值了"。开发环境装的是 6.9.2，
同一个 qfluentwidgets 1.11.3 正常 ⇒ 只有构建环境（yolobuild 里 6.11.3）
出的包有病，极难在开发机上复现（用户 2026-11-21 报的就是这个）。

修法是给内部 QLineEdit 一个**足以放下最长文本的最小宽度**：6.9/6.10 上它
远小于可用宽度，布局照旧拉伸，视觉零变化；6.11+ 上它正好托住被压扁的
编辑框。Qt 只认"最小宽度"，不会因此变成固定宽。

⚠️ 只在我们自己的控件上调用；直接用 qfluentwidgets 的 spin 的地方
（如拼版角度框）必须显式调一次，否则仍会被压扁。

---

## `desktop.components.create_task_dialog`

源码：[`desktop/components/create_task_dialog.py`](../../desktop/components/create_task_dialog.py)

**创建任务弹窗**（``docs/tasks/bpm.md`` 的 M3）。

用户 2026-10-05 的要求（原文，历史记录）：

> 任务列表中 导入PDF 改成 "创建任务"，出现弹窗
>
> - 默认任务流程/自定义任务流程 checkbox 组件
> - 自定义任务流程下面有任务流程bpmn 节点渲染，默认是 task_default.bpmn 的
>   节点渲染（自定义初值即默认模板），同时提供按钮 "编辑流程" 点击调用 bpmn 自定义面板……

## 2026-11-17 两轮改造（均出自用户当日反馈）

第一轮：撤「使用自定义任务流程」复选框——默认流程本身就可编辑。

第二轮（本轮）：**编辑器直接常驻**——

> 默认就直接展示流程编辑功能，不再通过点击 "编辑流程" 触发

面板内容区从此就是 :class:`~desktop.components.bpmn_editor_panel.BpmnEditorPanel`
（工具栏 + 画布 + 「恢复默认」），打开页面即可拖节点/连线/改名；
「编辑流程」按钮与只读预览图（``BpmnView``）整体退役：

::

    选择 PDF   [选择文件…]  已选择：xxx.pdf     ← 流程不吃源文件时**整行隐藏**
    说明文字（随是否编辑过变化，含步骤串——"当前流程"由它承担）
    ┌ BpmnEditorPanel（工具栏 + 画布 + 恢复默认）┐   ← 恒在、恒可编辑
    └────────────────────────────────┘
    共 5 步：提取图片 → …（摘要随编辑实时刷新）
    ────────────────────────────
    [取消]  [创建任务]

（选文件行在上、说明行紧贴编辑器——用户 2026-11-17 截图要求两行对调。）

落不落自定义图仍由 :attr:`_flow_edited` 判：**编辑器内容变过**（收到
``diagram_changed``）才算自定义（``result_diagram()`` 传图落盘）；没动过返回
``None``，store 走**字节拷贝**默认模板。点编辑器工具栏的「恢复默认」清掉
标记，回到字节拷贝语义。

⚠️ **合法性校验挪到点「创建任务」时**（原来在编辑器的「保存流程」里，
而那个按钮已随常驻编辑器一起退役）：:func:`desktop.steps.validate.validate_flow`
报硬错误就 toast 并挡下本次提交；警告只提示不拦。未编辑过（默认模板）
不校验——那份文件本来就是好的。

三层结构（每层只干一件事）：

- :class:`CreateTaskPanel` —— 弹窗内容；
- :class:`CreateTaskDialog` —— 把它装进外壳的薄壳；
- :mod:`desktop.pages.tasklist.page` —— 拿到结果后走原有的指纹查重 → 建任务
  → 预热详情页链路（**不重复实现导入逻辑**）。

⚠️ **没编辑过不传图**（:meth:`CreateTaskPanel.result_diagram` 返回 ``None``）：
默认流程 = ``desktop/static/task_default.bpmn`` 这份文件，由 store **原样字节
拷贝**进任务目录。过一次 ``FlowDiagram.to_xml`` 会把它重新序列化，而
``FlowDiagram`` 不建模连线上的端口标记（``guji:port``）——那会把信息抹掉。

### 模块常量

| 名称 | 值 |
| --- | --- |
| DIALOG_TITLE | `"创建任务"` |
| DEFAULT_HINT_PREFIX | `"使用默认任务流程（下方编辑器可直接改）："` |
| CUSTOM_HINT | `"使用自定义任务流程（已修改，下方编辑器可继续调整）："` |
| EMPTY_PDF_HINT | `"可留空，之后在任务详情里补选"` |
| PDF_STATE_MAX_WIDTH | `420` |

### `class CreateTaskPanel(QWidget)`

创建任务弹窗的**内容**（不含 Dialog 外壳，便于自测直接实例化）。

对外只认三件事：:meth:`selected_pdf`（选了哪个 PDF）、
:meth:`result_diagram`（用哪份流程图建任务）、:meth:`uses_custom_flow`
（流程是否编辑过）。任务列表页拿这三样走原有的建任务链路。

⚠️ 流程**编辑器恒在**（用户 2026-11-17：默认直接展示编辑功能，不再点
「编辑流程」触发）——编辑走 :attr:`editor_panel`，改动实时生效。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(parent=None, flow: FlowDiagram \| None=None, *, outer_margins: bool=True)` | ``outer_margins``：要不要自带外层留白（默认带，弹窗形态需要）。 |
| `editor_panel()` | 内嵌的常驻编辑器（:class:`BpmnEditorPanel`；``reset()`` 重建后换新实例）。 |
| `reset_button()` | 「恢复默认」按钮（编辑器工具栏那颗；兼容旧调用方/自测的入口）。 |
| `current_diagram() -> FlowDiagram` | 当前**显示**的图（未编辑 = 默认模板那份的副本，编辑过 = 用户那张）。 |
| `set_pdf(path: Path) -> None` | 设已选 PDF（自测与"创建后直接进详情"的快路径用）。 |
| `clear_pdf() -> None` | 清掉已选 PDF（页面上那个「清除」按钮、:meth:`reset` 与自测共用）。 |
| `reset() -> None` | 回到**刚打开**的样子（用户 2026-10-06：上一次创建任务信息要清掉）。 |
| `selected_pdf() -> Path \| None` | — |
| `set_custom_diagram(diagram: FlowDiagram) -> None` | 换流程图：整张交给编辑器（它内部拿副本），并标记"已编辑"。 |
| `result_diagram() -> FlowDiagram \| None` | 用哪份流程图建任务。 |
| `uses_custom_flow() -> bool` | 流程是不是**自定义**的（= 编辑器内容变过；兼容旧调用方保留此名）。 |
| `set_custom_mode(enabled: bool) -> None` | 设"是否自定义流程"（自测兼容入口；等效于标记已编辑）。 |
| `can_submit() -> bool` | 能不能点「创建任务」。 |
| `submit() -> None` | 点「创建任务」：流程合法就发 :attr:`submitted`，**不碰窗口**。 |
| `reject() -> None` | 取消：**只发 :attr:`cancelled`，不碰窗口**。 |

##### `__init__(parent=None, flow: FlowDiagram | None=None, *, outer_margins: bool=True)`

``outer_margins``：要不要自带外层留白（默认带，弹窗形态需要）。

⚠️ 内嵌进**创建任务页**时传 ``False``：页面根布局已有
``SPACE_XL`` 边距，面板再 pad 一层就成了"任务名称顶格、创建任务
多缩进 24px"的双层缩进（用户 2026-10-06 截图确认）。与
``ImpositionPanel(enable_switch=…)`` 同一条纪律——宿主专属的布局
差异用构造参数声明，组件不猜自己在哪。

``flow``：编辑器的初值（缺省 = 默认模板）。调用方显式给了就视为
"用户带来的自定义图"（要落盘）。

##### `reset_button()`

装饰器：`property`

「恢复默认」按钮（编辑器工具栏那颗；兼容旧调用方/自测的入口）。

⚠️ 没有了面板级的「编辑流程」按钮：编辑器恒在，无需入口。

##### `clear_pdf() -> None`

清掉已选 PDF（页面上那个「清除」按钮、:meth:`reset` 与自测共用）。

⚠️ 文案要回到"可留空"那句——留着"已选择：xxx.pdf"却其实没选文件，
用户会以为文件还在（界面上一个假的已选状态比没有更糟）。
⚠️ **发信号时把被清掉的路径带出去**：任务名是选 PDF 时自动填的文件名，
文件被清掉后那个名字也得跟着回退（见 ``CreateTaskPage._on_pdf_cleared``），
否则会留下一个指向已清掉文件的名字。

##### `reset() -> None`

回到**刚打开**的样子（用户 2026-10-06：上一次创建任务信息要清掉）。

清三样：已选 PDF、「编辑过流程」标记、编辑器内容（重建回默认模板
那份）。

⚠️ **编辑器内容也要清**：用户编了半天流程，建完任务再进来却还带着
那张图——他要建第二个任务时会以为"又得从头编一遍"（其实这是上一本
书的流程）。重建回 ``load_custom_init()`` 才是"每次都从初值起步"的
干净语义（2026-10-07 事故回归钉见自测 ``_check_create_page_reset``）。

##### `set_custom_diagram(diagram: FlowDiagram) -> None`

换流程图：整张交给编辑器（它内部拿副本），并标记"已编辑"。

供外部喂图（自测 / 将来"带入上次流程"）用；用户手上普通的编辑直接
在常驻编辑器里做，不需要调这里。

##### `result_diagram() -> FlowDiagram | None`

用哪份流程图建任务。

- **编辑器内容变过**：返回用户编的那张图（store 会写进 ``flow.bpmn``）；
- **没动过**：返回 ``None`` —— 语义是"用默认模板"，store 会**原样字节
  拷贝** ``task_default.bpmn``，不经 ``FlowDiagram`` 的重新序列化
  （那会把连线上的 ``guji:port`` 抹掉）。

##### `set_custom_mode(enabled: bool) -> None`

设"是否自定义流程"（自测兼容入口；等效于标记已编辑）。

⚠️ 只动标记，不换编辑器内容——要喂图走 :meth:`set_custom_diagram`。

##### `can_submit() -> bool`

能不能点「创建任务」。

⚠️ **不再要求已选 PDF**（用户 2026-10-06：「PDF 输入不是必须的」）：
先把任务建出来、之后再去详情页补文件也是常见做法。所以这里恒为
True——按钮的可用性不该由"还没挑文件"决定（用户同一条反馈：
「创建任务按钮不必等上传 pdf 才可以点」）。

真要拦，只剩两种情况：建任务的过程中（重复点击，归宿主页面的
``_busy``），以及**流程不合法**（见 :meth:`_validate_flow`）。

##### `submit() -> None`

点「创建任务」：流程合法就发 :attr:`submitted`，**不碰窗口**。

⚠️⚠️ 这里原来有一句 ``self.window().close()``，面板被内嵌进
**创建任务页**之后它就是**整个主窗口**——点一次「创建任务」把整个
程序关掉（用户 2026-10-06 报："创建任务成功，但是程序 gui 不可见了"）。
和 :meth:`reject` 同一条纪律：**面板只发信号，去哪儿由宿主决定**
（弹窗时期宿主接 ``dialog.accept()``，页面时期宿主切到详情页）。

##### `reject() -> None`

取消：**只发 :attr:`cancelled`，不碰窗口**。

⚠️ 原实现是"关掉 ``self.window()``"。面板被内嵌进页面后，那等于
"点取消把整页关掉"（用户 2026-10-06 改二级页面后暴露）。关窗交给
宿主：弹窗时期接 ``dialog.reject()``，页面时期切回列表。

### `class CreateTaskDialog`

把 :class:`CreateTaskPanel` 装进外壳的薄壳。

⚠️ 离屏自测**不会**真弹模态：直接实例化 :class:`CreateTaskPanel` 验逻辑，
或 monkeypatch 本类的 :meth:`exec`（项目硬规则：离屏自测里绝不真弹模态）。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(parent=None, flow: FlowDiagram \| None=None)` | — |
| `exec() -> bool` | 弹窗。返回 True = 用户确认（PDF 可留空，见 :meth:`can_submit`）。 |
| `selected_pdf() -> Path \| None` | — |
| `result_diagram() -> FlowDiagram \| None` | 用哪份流程图建任务（⚠️ 任务列表页调的就是它；``None`` = 用默认模板）。 |
| `uses_custom_flow() -> bool` | — |

##### `result_diagram() -> FlowDiagram | None`

用哪份流程图建任务（⚠️ 任务列表页调的就是它；``None`` = 用默认模板）。

缺这个方法时 `page.import_pdf` 会 **AttributeError**，而按钮在
`try` 之外 ⇒ 自定义模式点「创建任务」直接没反应。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `default_hint(diagram: FlowDiagram) -> str` | 默认模式的完整提示：前缀 + **文件里真实的**步骤串。 |
| `load_custom_init() -> FlowDiagram` | 编辑器的初值（整张图）——即默认模板那份图。 |

#### `load_custom_init() -> FlowDiagram`

编辑器的初值（整张图）——即默认模板那份图。

⚠️ 历史别名：以前初值是独立的 ``desktop/static/task_detail.bpmn``，
2026-10-08 起只保留 ``task_default.bpmn``，自定义就是"从默认流程开始改"。
保留本函数只是为了兼容既有调用方（自测/截图脚本），新代码请直接用
:func:`desktop.steps.scheduler.load_default_diagram`。

模板缺失/损坏时返回空图（不抛）：调用方不必处理异常。

---

## `desktop.components.detect_stats`

源码：[`desktop/components/detect_stats.py`](../../desktop/components/detect_stats.py)

检测结果统计组件（第二步右侧）：按页形态分类统计，总览 / 明细两级。

数据由宿主（`DetectMixin._refresh_detect_stats`）计算后经 `set_results`
灌入：分类规则唯一实现在 `utils.box_geometry.classify_page_slots`（槽位
形态 → fullcontent / harfcontent / 单独页 / 无版框），本组件只管展示。

形态（用户 2026-12-01）：**手风琴**——标题行常驻，内容默认收起；点标题或
右侧箭头切换；宿主在「检测版框」跑完后调 :meth:`expand` 自动展开显示结果。

分类按钮**两列排布**省行数：1 项独占整行；2 项一行各半；3 项＝两 + 一
（落单的独占整行）；4 项＝两行各两项。

### 模块常量

| 名称 | 值 |
| --- | --- |
| LIST_MAX_HEIGHT | `168` |

### `class DetectStatsWidget(QWidget)`

「检测结果统计」：总览四级分类页数，点进某类查看页码明细。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(parent=None)` | — |
| `eventFilter(obj, event) -> bool` | 点标题文字＝点箭头：切换展开/收起。 |
| `set_expanded(expanded: bool) -> None` | 展开 / 收起统计内容；收起时顺手退回总览（下次展开不是停在明细）。 |
| `toggle() -> None` | 在展开 / 收起之间切换（标题与箭头共用）。 |
| `expand() -> None` | 自动展开：宿主在「检测版框」跑完后调用（用户 2026-12-01）。 |
| `set_results(total: int, classes: dict[str, list[tuple[int, str]]], book_note: str='') -> None` | 灌入统计结果：``total`` 总页数；``classes`` 分类键 → [(行号, 页码)]。 |
| `show_overview() -> None` | 回到总览（返回按钮与数据刷新后的兜底都走这里）。 |
| `show_detail(class_key: str) -> None` | 打开某分类的页码明细。 |

##### `set_results(total: int, classes: dict[str, list[tuple[int, str]]], book_note: str='') -> None`

灌入统计结果：``total`` 总页数；``classes`` 分类键 → [(行号, 页码)]。

``book_note`` 是**全书级**结论（``utils.book_layout`` 判出来的单栏书
提示，或整幅书里冒出半幅的可疑提示）。⚠️ 它**不再展示成段落**
（用户 2026-12-01：说明文字去掉），只用来决定标题要不要带上
「· 全书判读」后缀。

---

## `desktop.components.dialog_shell`

源码：[`desktop/components/dialog_shell.py`](../../desktop/components/dialog_shell.py)

BPM 各弹窗共用的**外壳**：标题 + 内容 + 底部按钮。

## 为什么不用 qfluentwidgets 的 ``Dialog``

``Dialog``（``MessageBox`` 的子类）的签名是 ``(title, content: str, parent)``，
它只支持"一段文字 + 两个按钮"：

- 第二参是**字符串** content（塞进 ``BodyLabel``），传控件会在
  ``FluentLabelBase.__init__()`` 处报 ``takes 1 to 2 positional arguments``；
- 它**没有** ``viewLayout()``——那是我们当初误以为存在的 API。

而这三个弹窗要放的是一整套流程面板（节点图 + 工具栏 + 状态行）。于是
:func:`shell_dialog` 用普通 ``QDialog`` + qfluentwidgets 的按钮自己搭。

⚠️ 这个坑是**三个弹窗同时踩中**的（创建任务/ 编辑流程 / 查看流程），而且
自测全都直接实例化 Panel、从不构造外壳，所以一直没人发现。凡是"点按钮就
炸、但自测全绿"，先怀疑外壳。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `shell_dialog(title: str, panel: QWidget, parent=None, *, size=(920, 620), ok_text: str='确定', cancel_text: str='取消', on_ok=None, on_cancel=None, show_cancel: bool=True, own_chrome: bool=False, resizable: bool=False, min_size: tuple[int, int] \| None=None, fit_height: bool=False) -> QDialog` | 搭一个模态弹窗，返回 ``QDialog``。 |

#### `shell_dialog(title: str, panel: QWidget, parent=None, *, size=(920, 620), ok_text: str='确定', cancel_text: str='取消', on_ok=None, on_cancel=None, show_cancel: bool=True, own_chrome: bool=False, resizable: bool=False, min_size: tuple[int, int] | None=None, fit_height: bool=False) -> QDialog`

搭一个模态弹窗，返回 ``QDialog``。

:param panel: 内容面板（三个 ``*Panel`` 之一）。
:param on_ok: 点确定回调（默认关闭弹窗）。
:param show_cancel: ``False`` = 只留一个按钮（如"查看流程"只读态）。
:param own_chrome:
    ``True`` = **面板自带标题与按钮行**（``CreateTaskPanel`` 就是这种），
    外壳不再加——否则同一弹窗里会出现两套标题、两排按钮。
:param resizable:
    ``True`` = 标题栏给「最小化 / 最大化」按钮，窗口可自由拉伸（用户
    2026-11-18：「选择子任务弹窗要显示窗口功能，放大缩小」）。默认
    ``False`` 保持既有弹窗的固定观感——小弹窗（确认框、导出框）不需要
    最大化按钮，多了反而让人误以为能拉成任意形状。
:param min_size: 仅 ``resizable`` 时有意义：窗口的**最小**尺寸。默认取
    ``size`` 的 3/4——不锁死成开窗尺寸，小屏上才缩得回屏幕里。
:param fit_height:
    ``True`` = 高度**按内容量**（取 ``size[1]`` 与内容所需高度的较大值），
    不再认死 ``size`` 里那个数。用户 2026-11-27 报的「Linux 下关于弹窗高度
    被压缩、文字挤在一起」就是写死高度造成的：Windows 字体行高偏小、
    180px 刚好够四行；Linux（Noto/思源，行高更大）同样四行要 ~230px，
    而布局最小高度大于窗口高度时 Qt 只能**裁着摆**，行与行就叠上了。
    ⚠️ 量高度必须在本函数**排完布局之后**：``heightForWidth`` 才带着
    边距/间距/按钮行，先 resize 再量只会拿到上半截。

⚠️ 面板自带的按钮**只是外观**，真正决定"确定/取消"的是本外壳：
面板上的按钮是给自测与"无外壳直接用面板"的场景留的。

---

## `desktop.components.flow_dialog`

源码：[`desktop/components/flow_dialog.py`](../../desktop/components/flow_dialog.py)

流程弹窗（查看 / 编辑 bpmn 文件），任务详情页与创建任务弹窗共用。

对应 ``docs/tasks/bpm.md``：

> 按照 bpmn 节点渲染节点……**同时可以修改 bpmn 节点**

## 两个入口

- **任务详情页**页头的「查看 / 编辑流程」——看当前任务实际在跑的流程；
- **创建任务**弹窗里的「编辑流程」——建任务之前把流程编好。

## 为什么打开就是编辑态（2026-10-05 第三轮）

上一版是"只读图 + 一个「编辑流程」按钮"，点一下才换成画布。用户反馈
「流程编辑现在还无法做到编辑流程」——多一跳不是主因，**主因是画布上什么
按钮都没有**（加节点/删除/改名全是死代码）。现在内容区直接就是
:class:`~desktop.components.bpmn_editor_panel.BpmnEditorPanel`：工具栏摆在
最上面，"能做什么"一眼可见。只读场景传 ``editable=False`` 即可。

## 有意取舍

⚠️ 改完流程**不自动重建详情页**。步骤条/两个栈全要重排，而页面此刻可能正
跑着某一阶段（进度条在动），重建会撕碎运行态。所以只落盘 + 提示"重新进入
任务生效"，让用户在安全时机自己切。宿主（``flow_mixin``）负责这条提示。

### 模块常量

| 名称 | 值 |
| --- | --- |
| DIALOG_TITLE | `"任务流程"` |
| VIEW_HINT | `"这是本任务当前在用的流程（就是 tasks/<任务号>/flow.bpmn 这份文件）。"` |
| EDIT_HINT | `"从左侧面板拖一个节点到画布即可添加（已经有的会置灰）；按住节点边上的圆点拖到目标节点即可连线（上下左右四个连接点，…"` |

### `class FlowPanel(QWidget)`

流程弹窗的**内容**（不含外壳，便于自测直接实例化）。

对外只认三件事：:meth:`result_diagram`（保存后的图，``None`` = 没保存）、
:meth:`edited`（是否点过保存）、:meth:`done`（结束信号）。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(diagram: FlowDiagram, parent=None, *, editable: bool=True, reset_factory=None, embedded: bool=False, close_window: bool=True, show_buttons: bool=True)` | ``embedded``：**内嵌到别的页面**里（创建任务页），藏掉自带标题 |
| `edited() -> bool` | 用户是否点过「保存流程」。 |
| `result_diagram() -> FlowDiagram \| None` | 保存后的图；只看了没保存（或取消）返回 ``None``。 |
| `result_layout()` | 兼容旧调用：没有单独的"布局对象"了（坐标就在图里），返回 ``None``。 |
| `accept() -> None` | 保存：把（可能改过的）图交给宿主，并关窗。 |

##### `__init__(diagram: FlowDiagram, parent=None, *, editable: bool=True, reset_factory=None, embedded: bool=False, close_window: bool=True, show_buttons: bool=True)`

``embedded``：**内嵌到别的页面**里（创建任务页），藏掉自带标题
——宿主已经有标题了，两套标题会让人以为进了两个窗口。

``close_window``：结束时要不要去关所属窗口。⚠️ 内嵌/独立**页面**里
``self.window()`` 就是**那一页**，原来的 ``_close_window`` 会把整页
关掉（用户点"取消"结果页面消失）。这两种场合传 ``False``，改由宿主
听 :attr:`done` 信号自己切页。

##### `accept() -> None`

保存：把（可能改过的）图交给宿主，并关窗。

⚠️ 保存前先过**合法性校验**（:func:`desktop.steps.validate.validate_flow`
——``docs/tasks/bpm测试.md``：不合法的流程在保存时当场拒绝）。
硬错误（如「PDF排版」不在最后、没有任何可执行步骤）弹提示**不落盘**；
警告（缺判断节点之类）只提示，不拦。

### `class FlowDialog`

把 :class:`FlowPanel` 装进外壳的薄壳。

⚠️ **唯一弹窗入口是** :meth:`exec`；自测不碰它（离屏真弹模态会挂住进程），
改用 :meth:`build_panel` 直接拿内容面板。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(diagram: FlowDiagram, parent=None, *, editable: bool=True, reset_factory=None)` | — |
| `build_panel() -> FlowPanel` | 暴露内容面板（自测用：不弹窗也能验面板行为）。 |
| `exec() -> bool` | — |
| `result_diagram() -> FlowDiagram \| None` | — |

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `summarize(diagram: FlowDiagram) -> str` | 一行摘要：几句话讲清这条流程要跑哪几步、在哪儿分支。 |

---

## `desktop.components.imposition.canvas.constants`

源码：[`desktop/components/imposition/canvas/constants.py`](../../desktop/components/imposition/canvas/constants.py)

拼版画布的常量：配色、手柄/旋转钮几何、缩放手感、贴图采样档位。

### 模块常量

| 名称 | 值 |
| --- | --- |
| HANDLE_RADIUS | `5` |
| ROTATE_KNOB_RADIUS | `6` |
| ROTATE_KNOB_GAP | `26` |
| ROTATE_ARC_GAP | `5.0` |
| ROTATE_ARC_START | `210` |
| ROTATE_ARC_BARB | `4.0` |
| MIN_RECT | `4.0` |
| EDGE_HIT_PX | `6` |
| SNAP_DEGREES | `15.0` |
| SPINE_OVERHANG_PX | `12.0` |
| WHEEL_ZOOM_STEP | `1.15` |
| ZOOM_MIN | `0.2` |
| ZOOM_MAX | `8.0` |
| WHEEL_REPAINT_MS | `30` |

---

## `desktop.components.imposition.canvas.widget`

源码：[`desktop/components/imposition/canvas/widget.py`](../../desktop/components/imposition/canvas/widget.py)

图片拼版操作画布：**白底**上拖动 / 缩放拉伸 / 旋转两张源图。

坐标体系与落盘完全一致——**源图像素，左上原点，x 向右、y 向下**
（``desktop.services.imposition``）。控件把「所有图的外接框」等比缩放到可视区，
用 ``px_per_unit`` 在「图坐标」与「控件像素」之间换算；用户拖动/缩放/旋转
得到的结果直接写回 ``drafts/imposition.json`` 的 ``items``，由
``compose_page`` 原样采用——所见即所得。

**拼版没有纸张**（用户 2026-09-30：「这个拼版不需要设置纸张，只需要背景是
白色的就行，后续提交的时候根据图片的四个区域合并出一张图片」）：画布就是一块
白底，没有纸张矩形、也没有边界线；产出图由服务层按「所有图外接框」紧裁。

交互（用户定的观感）：
- **点击某张图 → 选中**：选中的图带一圈**常显的细虚线**（选中状态，
  **跟着图一起转**——用户 2026-09-30 报过"旋转后高亮框不跟着转"），
  框外上方同时挂一个**常显的旋转圆钮**（用户 2026-10-23）；
  **按住鼠标操作期间**才在细框上补出手柄的完整虚线框，**一松手回到
  细框**（2026-09-30：选中态要一直看得见，右侧旋转控件跟着切到这张图）；
- **选中的图永远画在最上面**（用户 2026-10-10：类似 CSS 里 ``z-index``
  更大）——两图重叠时，被压住的那张一旦选中就得浮上来，否则看不清在
  操作哪张；命中判定（``_item_at``）同样优先命中选中图；
- **切页 / 点空白处 → 取消选中**（右侧图片操作区随之灰掉）；
- **双击某张图 → 编辑整页组合**；**双击两图之外的空白处 → 预览左右组合**
  （整页按产出口径合成的效果，``emit`` 给控制器开预览弹窗，画布自己不管弹窗）；
- **滚轮 → 缩放视图**（以光标为锚点，松开即停在当前倍率）：缩放只改
  ``_px_per_unit`` 与偏移两个数，不解码、不重排；重绘**不在滚轮事件里直接
  要**——滚轮/触控板连发时一秒能来上百个事件，直接要就是把大图重绘拉到
  事件率。渲染合并策略见 ``wheelEvent`` / ``_on_wheel_frame``：滚动期间每
  帧最多重绘一次、走**快速档**（不做平滑采样），停稳后补一帧高质量重绘；
- 未按下时靠**光标**提示可抓的位置：图内 `OpenHand`、四角/四边缩放光标、
  框外上方圆钮处 `Cross`；
- 点某张图 → 选中；框内拖动 → 整体移动；**四角**手柄 → 缩放（按住 Shift
  等比）；**四条边整条都是命中带** → 只改一个维度；**框外上方的小圆钮** →
  旋转（选中后常显，**在图片外面**用左键拖动；按住 Shift 吸附到 15°）；
  松手 emit ``items_changed``（拖动过程中只重绘）；
- **红色对齐线**恒显（**两图页**）：两图 rect 中心中点所在的竖线
  （``SPINE_COLOR``）——整版/单图旋转时拿它当"转没转歪"的对比基准；
  **单图页只认横图（源图宽>高）**（2026-09-30 用户定：单独一张半页图片
  不需要显示中间红线；单独一张整幅对开（横图）仍要）——判据用源图
  宽高比（竖图=半页/单页、横图=整幅对开），文件名后缀认不出"无后缀的
  半页图"；整版旋转走 ``rotate_whole``（滑块增量，绕该中点公转+自转），
  单图绝对角度走 ``set_item_rotation``，两者都只重绘、由控制器择机 commit；
- **灰色截图范围框**恒显（``CROP_COLOR``）：两图旋转后外接框的并集——
  上下左右最外侧点组成的虚线矩形，与产出图的紧裁范围是同一套几何
  （``services.imposition.page_bounds``），转一转就能看到范围跟着变。

**⚠️ 不限制图片位置/大小**（用户：「图片拉伸、移动后可能超出原本界限，现在是
不显示了，现在不要限制」）：拖动与缩放**都不夹在某个范围内**，画布也**不做
裁剪**——画到哪就是哪，可视范围按所有图的外接框自适应，打开一页就能看全。

⚠️ ``rotation`` 是**顺时针角度**（与 Qt ``QPainter.rotate`` 同向），绕该项
``rect`` 的中心转——与 PIL 合成侧的取负口径配套（见 services.imposition）。

本文件只放**主类骨架**（信号 / 构造 / 对外 API / 编辑入口）；坐标换算见
:mod:`.geometry`、渲染见 :mod:`.paint`、鼠标与滚轮见 :mod:`.interaction`。

### `class ImpositionCanvas(_PaintMixin, _InteractionMixin, _GeometryMixin, QWidget)`

拼版画布：白底上拖动/缩放/旋转两张图；``items_changed`` 发出图坐标。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(parent=None)` | — |
| `set_page(items) -> None` | 设置这一页的版面（图坐标即源图像素）；**不选中任何图**。 |
| `clear_page() -> None` | 清空（无拼版页时用）：只留白底。 |
| `items() -> list[dict]` | 当前版面（合成像素，已四舍五入到两位）。 |
| `selected() -> int` | 当前选中的槽位下标（-1 = 未选中）。 |
| `select(index: int) -> None` | 外部选中某个槽位（右侧面板切换时用）。 |
| `has_items() -> bool` | — |
| `frame_visible() -> bool` | 当前是否画**带手柄的完整操作框**（= 鼠标按住期间）。 |
| `rotate_selected(delta_deg: float) -> None` | 把选中的图旋转 ``delta_deg``（顺时针为正），并立即上报。 |
| `rotate_whole(delta_deg: float) -> None` | **整版旋转** ``delta_deg``（顺时针为正）：两张图绕公共中心转。 |
| `set_item_rotation(angle_deg: float) -> None` | 把选中的图的旋转设为绝对角度（绕自身 rect 中心，只重绘不上报）。 |
| `spread_rotation() -> float \| None` | 整版当前的"平均旋转角"（收敛到 [-180, 180)；无图返回 None）。 |
| `selected_rotation() -> float \| None` | 选中图当前的旋转角（无选中返回 None）。 |
| `zoom_in() -> None` | 放大一档（×1.25，夹在适配倍率上下限内）。 |
| `zoom_out() -> None` | 缩小一档（÷1.25，最小到 ``ZOOM_MIN``）。 |
| `refit() -> None` | 按当前 items 重新适配可视区并重绘（整版旋转后外接框变了）。 |
| `flush_pending() -> bool` | 把"还没松手"的编辑结果补发出去（切页/切步骤/离开时调）。 |

##### `set_page(items) -> None`

设置这一页的版面（图坐标即源图像素）；**不选中任何图**。

⚠️ 参数**只有 items**：拼版没有纸张（用户 2026-09-30），可视范围按
「所有图的外接框」自适应，不再有一个"纸张矩形"要摆。
⚠️ 每次载页都**清空选中**（用户 2026-09-30：切页后右侧「操作当前
图片」区不激活，点击某张图才选中）。

##### `frame_visible() -> bool`

当前是否画**带手柄的完整操作框**（= 鼠标按住期间）。

平时选中的图另有常显细框（``_draw_selected_border``，含框外那个
常显的旋转钮），不算在内。

##### `rotate_whole(delta_deg: float) -> None`

**整版旋转** ``delta_deg``（顺时针为正）：两张图绕公共中心转。

公共中心 = 两图 ``rect`` 中心的**中点**（也就是红色对齐线所在的竖线，
见 ``_spread_center_units``）。每张图"中心绕公共中心公转 + 自身
``rotation`` 叠加"——两图的相对位置、相对角度都不变，对齐线也不动，
用户拖滑块时看到的就是整版在一根固定的中线上左右倾摆。

⚠️ 只重绘**不上报**：滑块会连续吐增量，落盘交给控制器在停顿后统一
``flush_pending``（与拖动的"松手才上报"同一策略）。

##### `spread_rotation() -> float | None`

整版当前的"平均旋转角"（收敛到 [-180, 180)；无图返回 None）。

单图自转过后两图角度可能不同，这里取平均当作整版角度——滑块就以
这个值为基准继续吐增量，两图的角度差原样保留。

##### `refit() -> None`

按当前 items 重新适配可视区并重绘（整版旋转后外接框变了）。

⚠️ 滚轮缩放倍率与空白拖动画布的平移一并归一：这里语义就是
"回到打开时的样子"。

##### `flush_pending() -> bool`

把"还没松手"的编辑结果补发出去（切页/切步骤/离开时调）。

与 ``print_layout_canvas.flush_pending`` 同一理由：``items_changed``
只在松手时发，拖住不放直接切走会让这一下改动永久丢失。

---

## `desktop.components.imposition.confirm_delete`

源码：[`desktop/components/imposition/confirm_delete.py`](../../desktop/components/imposition/confirm_delete.py)

「批量删除拼版页」确认弹窗（**模块一：选择拼版** 的 UI）。

用户口径（2026-09-30）：
- **宽度固定**：弹窗不再随文字一行拉到很宽，正文允许折成多行；
- **逐页列名**：多选时用户看不清要删的是哪几页，正文下方按
  「第一页：图名 · 图名」逐行列出被勾选的页（与左列清单同源文案）；
- **高度封顶**：勾选的页再多，弹窗也不能无限变高——列表放进滚动区，
  超出封顶高度出现滚动条。

⚠️ 底座是 :class:`~desktop.ui.confirm_dialog.ConfirmDialog`（真窗口 ``QDialog``
+ 置顶/防连点/宿主点击静音三条防线）。**不能**用 qfluentwidgets 的
``MessageBoxBase`` / ``MessageBox``：它们的 ``MaskDialogBase`` 会
``setWindowFlags(Qt.FramelessWindowHint)``，把窗口降级成 ``Qt::Widget``
——弹窗于是变成主窗口里的**子控件遮罩层**（``isWindow() == False``），
不是窗口，就没有"模态窗口"该有的激活与焦点语义。实机（2026-10-26 用户报）
表现为：点「删除」不生效、电脑还"当当当"响。

2026-11-15 用户再报"有时候点确认框会当当响"——那时底座已是对的，响的是另一条
路（点到弹窗外的宿主窗口 / 连点穿透），三条防线就是那次补的，现在收在
``ConfirmDialog`` 里由全仓共用。

宿主（唤起与删除落盘）见 ``desktop/pages/taskdetail/imposition_pages.py``
的 ``_on_imposition_batch_delete``。

### 模块常量

| 名称 | 值 |
| --- | --- |
| DIALOG_W | `520` |
| LIST_MAX_H | `264` |

### `class BatchDeleteConfirmDialog(ConfirmDialog)`

批量删除拼版页的确认框：正文折行 + 逐页列名 + 列表滚动。

``exec()`` 走 ``QDialog`` 的嵌套事件循环：点「删除」= ``accept()``
（返回真），点「取消」/按 Esc = ``reject()``。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(pages: list, parent=None)` | ``pages`` 是被勾选的 ``[(页下标, 页数据), …]``（原顺序）。 |

##### `__init__(pages: list, parent=None)`

``pages`` 是被勾选的 ``[(页下标, 页数据), …]``（原顺序）。

页数据只读它的 ``items``（两张源图），文案与左列清单同源
（``page_source_stems`` + ``page_label``）。

---

## `desktop.components.imposition.page_list.list_widget`

源码：[`desktop/components/imposition/page_list/list_widget.py`](../../desktop/components/imposition/page_list/list_widget.py)

左列拼版页清单（``ImpositionPageList``）主类骨架：信号 / 构造 / 数据 / 视口。

拆包后的职责划分：条目与「＋ 选择拼版」见 :mod:`.entries`，批量悬浮框见
:mod:`.select_bar`，右键菜单见 :mod:`.menu`，勾选批量见 :mod:`.selection`，
拖动排序见 :mod:`.drag`。

### `class ImpositionPageList(_DragMixin, _MenuMixin, _SelectionMixin, QWidget)`

左列拼版页清单：滚动的页条目 + 底部固定的虚线「＋ 选择拼版」。

只认文案：``set_pages(captions)`` 灌入每页的副标题（两张源图名），
条目数即页数；当前页高亮由 ``set_current`` 控制。勾选了页，一条悬浮
操作框（``_SelectBar``）悬在页码栏右侧中部（可拖动），提供
「取消选择 / 批量删除」。

页条目支持**按住上下拖动排序**，交互口径（用户 2026-09-30 三稿：拖动
中清单不留空档）：按下后**本体留在原位置灰**，一张等大的「幽灵卡」
跟着光标走，主色细线指示松手后落到哪——清单全程一动不动。**松手**
后幽灵卡滑进落点槽位、这才真正换位，随后发
``reorder_requested(from, target)``——``target`` 是**拖走之后**的插入
下标（调用方据此 pop/insert），拖回原位则不发。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(parent=None)` | — |
| `resizeEvent(event) -> None` | Qt 事件覆写：尺寸变化时重算布局 / 重新缩放。 |
| `set_float_host(host) -> None` | 把悬浮框的宿主换成外部装配层（拼版视图整体）。 |
| `entries() -> list[_PageEntry]` | — |
| `release_thumbs() -> None` | 丢掉每条已贴的缩略图位图（页码/副标题/勾选/当前页都不动）。 |
| `set_pages(captions: list[str], current: int=-1) -> None` | 按页数重建清单（``captions[i]`` 是第 i 页的副标题）。 |
| `ensure_visible(index: int) -> None` | 把第 ``index`` 页滚进视口（当前页切换 / 清单重建后都要走这里）。 |
| `visible_index_range(margin: int=3) -> tuple[int, int] \| None` | 左列**当前看得见**的页号闭区间（上下各多算 ``margin`` 条余量）。 |
| `set_current(index: int) -> None` | 高亮当前页（-1 = 无页）。 |
| `set_page_thumbs(thumbs: list) -> None` | 给每页条目灌缩略图（``thumbs[i]`` 是第 i 页的 ``QImage``/``QPixmap``， |
| `set_thumb_at(index: int, image) -> None` | 只给**指定条目**贴缩略图（``index`` 是它在当前清单里的位置）。 |
| `current() -> int` | — |

##### `set_float_host(host) -> None`

把悬浮框的宿主换成外部装配层（拼版视图整体）。

页码栏只有 150px 宽，框要「浮在页码栏**右侧**」就得允许它超出本列、
悬到右边画布上——挂到视图底下才行。``view.py`` 装配时调用；不设置
则兜底贴在清单内右缘、垂直居中。

##### `release_thumbs() -> None`

丢掉每条已贴的缩略图位图（页码/副标题/勾选/当前页都不动）。

离开「图片拼版」步骤时调：一本 2000 页的书左列贴着的位图是几百 MB。
回来时 ``set_pages`` 重建条目、宿主按缩略图管理者重新读盘贴回。

##### `set_pages(captions: list[str], current: int=-1) -> None`

按页数重建清单（``captions[i]`` 是第 i 页的副标题）。

勾选集合**按副标题跨重建保留**：拖动排序/加页不丢勾选；页被删掉
（副标题不在了）自然落选——批量删除自己就是靠这次重建清空的。

⚠️ **清单没变就只切当前页、不重建条目**（2026-11-21）：离开再回到
拼版步骤时宿主每次都调这里（``_refresh_imposition_view``），而一本
91 页的书重建 91 个 ``_PageEntry``（各自带 QLabel/QCheckBox/缩略图）
纯属白费——位图已经在离开时释放，条目对象没必要跟着换一遍。

##### `ensure_visible(index: int) -> None`

把第 ``index`` 页滚进视口（当前页切换 / 清单重建后都要走这里）。

只在那一页**完全看不见**时才滚（滚动条位置按"整条刚露出来"算），
已经在视口里就一点不动——键盘翻页时左列跟着走，但不会因为切页把
用户手动滚好的位置顶掉。

⚠️ **布局还没跑时必须补做**（用户 2026-11-21 报「方向键翻到超出可视
范围的那页，左列不跟着滚、那一页根本看不见」）：``set_pages`` 重建
条目后的**那一拍**里，条目几何还是 QWidget 默认值（高 30px、滚动条
max 还是 0）——照几何算出来"已经在视口里"或"滚不动"，于是什么都不做；
等布局算完范围变了也没人再问一次，当前页就永远停在视口外。现在的做法：
记进 ``_visible_pending``，由 :meth:`_apply_pending_visible` 在下一拍
补做，另有滚动条 ``rangeChanged`` 兜底（见 ``__init__``）。

##### `visible_index_range(margin: int=3) -> tuple[int, int] | None`

左列**当前看得见**的页号闭区间（上下各多算 ``margin`` 条余量）。

宿主的缩略图生成按这个范围筛（只给看得见的页生成实体）。只有
**还没有条目**（空清单）才给**空窗口** ``(0, -1)``——"什么都看不见
⇒ 什么都不生成"。

⚠️ 空清单**不能**给 ``None``（2026-12-17 生产复现）：``None`` 的语义
是"不筛"，而清空拼版的暂态里左列 0 条目、管理者却还压着上一版清单
的整批待办（105 页里没做完的 97 页），"不筛"会把它们一次性全排进
后台——每一页都要解码 + 主线程转 QPixmap + 落盘，而左列已经没有任何
条目，这批实体永远没人贴，纯粹是掉帧源。 ``(0, -1)`` 让 ``flush``
的窗口过滤自然交白卷（"窗口内的页都已就绪"同一条早退）。

⚠️ **布局还没跑时要给"第一屏"而不是整列**（2026-11-21 实测坑）：刚
``set_pages`` 出来的条目几何全是同一个默认值（都叠在 0 处），照几何
判"看得见"会把**整列 30 页**都算进窗口——首屏照样一次排满，改法就白
做了。判据是"条目高度还是 0"或"多个条目纵向位置完全一样"，那时一律
返回 ``0 .. margin*2+1``（宁可多生成一屏，也不排整本）；真正的范围
等布局完成后由 ``viewport_changed`` 再报一次。视口高度为 0（页面从没
显示过）同样按第一屏处理——"算不出来"绝不等于"整本都要"。

##### `set_page_thumbs(thumbs: list) -> None`

给每页条目灌缩略图（``thumbs[i]`` 是第 i 页的 ``QImage``/``QPixmap``，
``None`` 表示还没渲好）。

用户 2026-10-03：所有独立任务左栏都显示缩略图。**本方法只管贴图**，
解码/缓存/异步在宿主那边做（拼图模块页用
:class:`~desktop.workers.thumb_cache_worker.ImageThumbCacheWorker`，
与其余四个独立任务页同一份缓存与同一份逻辑）。

⚠️ 下标要**按条目自己的 index** 灌而不是按参数位置：``set_pages`` 重建
后条目的 index 是重建时的下标，两者一致；但拖动排序后条目的 index
仍是它创建时的下标，而 ``_entries`` 的**列表位置**才是当前页序——
所以这里遍历 ``_entries`` 并用 ``entry.index`` 取图。

##### `set_thumb_at(index: int, image) -> None`

只给**指定条目**贴缩略图（``index`` 是它在当前清单里的位置）。

⚠️ **"一张张到齐"的回填必须用它，不要用** :meth:`set_page_thumbs`：那个
方法会遍历**全部**条目逐个 ``set_thumb``，于是"380 张缩略图陆续到达"
变成 380 × 380 ≈ **7.2 万次** ``set_thumb``；而 ``set_thumb`` 每次都要
重跑一次 ``pixmap.scaled(SmoothTransformation)``（现在有"同一张图早退"，
但已贴过的那 379 条仍要走一遍字典查表 + 早退判断）。

实测（离屏，380 页拼版）：整列重灌 = **主线程连续占住 27.5 秒**，
用户看到的就是"程序卡死"；只贴单条 = **~0.03 秒**。

⚠️ 这里用**位置**（``_entries`` 的下标）而不是 ``entry.index``：调用方
传的是"清单里的第几页"（与页面清单同序），拖动排序后两者会分叉
——那种情况下贴错一条比不贴更难查。

无此条目（清单变短了/下标越界）时**静默忽略**：那是"用户正在翻页或
删页"，不该让一个迟到的缩略图把异常抛到事件循环外面。

---

## `desktop.components.imposition.page_thumb`

源码：[`desktop/components/imposition/page_thumb.py`](../../desktop/components/imposition/page_thumb.py)

拼版页的**"页面效果"缩略图实体**——按版面合成整页、落盘、带映射数据。

为什么是"实体"而不是内存合成（用户 2026-10-09 两轮报障的合流）：

1. 第一轮：一页拼版是两张图合成的页面（``3-l`` + ``4-r``），旧口径"每页取
   第一张源图当代表"让缩略图只显示半幅——缩略图必须按**页面效果**显示；
2. 第二轮（0002 任务实测）：内存合成依赖"页内每张源图的缩略图都已在内存"，
   任何一张没到就出**半张**；而且回填反查表只登记每页第一张，第二张到了
   也不重贴。用户拍板：**缩略图实体要生成落地**——组合成拼版图片另放一个
   目录，直接按 ``page1 page2`` 命名，做好映射数据。

本模块给两层东西：

- **纯函数**：:func:`page_signature`（这一页的内容签名：版面 + 每张源图的
  文件指纹——大小/mtime，编辑覆盖后指纹变 ⇒ 签名变 ⇒ 重生成）、
  :func:`compose_page_thumb_from_files`（从**全尺寸源图**直接合成整页
  缩略图，等比缩放解码、白底压平、rect 比例映射、绕中心顺时针旋转）、
  :func:`thumb_file_name` / :func:`load_page_index` / :func:`write_page_index`
  （``pageN.jpg`` 命名与 ``index.json`` 映射的读写）；
- **宿主侧管理者** :class:`PageThumbManager`：签名命中贴**落盘实体**、
  未命中排队交后台 worker（:class:`~desktop.workers.imposition_page_thumb_worker.ImpositionPageThumbWorker`）生成落盘——UI 永远
  只认实体文件，重进任务零生成。

两处宿主（任务流程的拼版详情页与独立拼图页）目录各归各（用户 2026-10-04
明确「singletask 和 taskdetail 不是一回事」）：任务写
``tasks/<id>/thumbnails/imposition_pages/``，独立区写
``singletask/<独立功能>/page_thumbs/``。

### 模块常量

| 名称 | 值 |
| --- | --- |
| INDEX_NAME | `"index.json"` |
| INDEX_VERSION | `1` |

### `class PageThumbManager(QObject)`

页面缩略图**实体**的管理者：命中贴实体、未命中排队后台生成落盘。

宿主只做三件事：刷新时对每页调 :meth:`pixmap_for`（命中回 QPixmap、
未命中回 ``None`` 占位并自动排队）→ :meth:`flush`（把排队页交后台
worker）→ 连 :attr:`page_ready` 把生成好的那条贴回左列。版面/源图
变了调 :meth:`invalidate`（宿主的防抖计时器到点后）。

⚠️ **只生成"看得见的那几页"**（2026-11-21，用户报拼版首屏要等 5 分钟）：
宿主用 :meth:`set_window_provider` 给出左列当前可见的页号范围，:meth:`flush`
只把**落在窗口里**的页交出去，窗口外的留在队列里等用户滚到那儿再生成
（与导入预览"只预渲染首屏"同一口径）。不设 provider 的宿主（旧调用/自测）
保持原行为：排队多少交多少。

一页实测：整页合成 24ms（开发机）。81 页整本跑一遍 2 秒，看着不多——
但在生产环境里它要和**整本拼版成品合成**（每页 0.5s 起、PIL 攥着 GIL）
抢同一个进程，实测被拖到 4~7 秒/页。先出可见页，剩下的等滚动，用户
打开就是"立刻有图"。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(out_dir: Path \| str, edge: int, submit: Callable, parent: QObject \| None=None, window_provider: Callable[[], tuple[int, int] \| None] \| None=None)` | ``out_dir`` 实体目录；``edge`` 最长边；``submit``＝宿主的 |
| `directory() -> Path` | — |
| `bind(out_dir: Path \| str) -> None` | 换目录（换任务/换独立功能）：状态全清、重读那份映射。 |
| `reset() -> None` | 清空内存态（映射/位图缓存/排队）；盘上实体不动。 |
| `release_pixmaps() -> None` | 只丢**内存里的缩略图位图**；映射与盘上实体不动。 |
| `reload() -> None` | 从盘上重读映射数据。 |
| `retain(count: int) -> None` | 页清单缩到 ``count`` 后：多出来的映射删掉、孤儿实体清掉。 |
| `pixmap_for(index: int, page: dict) -> QPixmap \| None` | 这一页的缩略图：实体命中回 QPixmap；映射对不上就排队补实体。 |
| `set_window_provider(provider: Callable[[], tuple[int, int] \| None] \| None) -> None` | 告诉管理者"左列现在看得见哪几页"（``None`` = 不按窗口筛）。 |
| `window() -> tuple[int, int] \| None` | 当前可见页号闭区间 ``(first, last)``。 |
| `window_batch_size() -> int` | 在飞的那一批里**窗口内**的页数（没在跑/不是窗口批则 0）。 |
| `pending_count() -> int` | 还没生成实体的页数（含窗口外的，自测/排障用）。 |
| `refresh_window() -> None` | 可见范围变了（滚动/翻页）：把新进窗口的页排进下一批。 |
| `flush() -> None` | 把排队的页交给后台 worker（一批一个；在跑就等它收尾续批）。 |
| `invalidate(indexes, pages: list) -> None` | 版面/源图变了：把这几页排进重生成批次（签名不匹配自然排队）。 |

##### `__init__(out_dir: Path | str, edge: int, submit: Callable, parent: QObject | None=None, window_provider: Callable[[], tuple[int, int] | None] | None=None)`

``out_dir`` 实体目录；``edge`` 最长边；``submit``＝宿主的
``run_worker(factory, wire)``（线程的创建与回收归宿主管）。

``window_provider``：可选，返回左列**当前可见**的页号闭区间
``(first, last)``（0 基）；返回 ``None`` = 判不出可见范围（窗口还没
布局出来），此时退化成"排队多少交多少"。

##### `release_pixmaps() -> None`

只丢**内存里的缩略图位图**；映射与盘上实体不动。

离开「图片拼版」步骤时调（用户 2026-11-21：离开就释放）。回来时
:meth:`pixmap_for` 命中映射会直接从盘上 ``QImage`` 重读——**不重新
合成**，所以这个释放是"白拿"的：省下内存，回来的代价只是磁盘读。

##### `retain(count: int) -> None`

页清单缩到 ``count`` 后：多出来的映射删掉、孤儿实体清掉。

⚠️ ``count <= 0``（文档还没灌进来/被清空的**暂态**）直接忽略——
空清单 ≠ "用户删光了所有页"，此刻拿着旧映射对账会把整批实体当
孤儿删光（实测：0002 任务上每次生成完紧跟一次空刷新，实体刚落盘
就被清掉，左列永远占位）。真正的删页走 ``count > 0`` 的对账。

##### `pixmap_for(index: int, page: dict) -> QPixmap | None`

这一页的缩略图：实体命中回 QPixmap；映射对不上就排队补实体。

- **映射命中**（这一页的签名与映射一致且实体文件读得出来）：直接
  回盘上那张——重进任务零生成；
- **映射不符**（没有实体/版面或源图变了/实体被暂态清掉后同一版面
  又回来了）：内存 memo 里有这一版就**先贴着**保显示，同时**排队**
  把实体补回盘上——显示与落盘最终一致（实测坑：只贴不排队的话，
  实体被清掉的页永远不会再落盘，重进任务就没图了）。

##### `set_window_provider(provider: Callable[[], tuple[int, int] | None] | None) -> None`

告诉管理者"左列现在看得见哪几页"（``None`` = 不按窗口筛）。

传的应当是个**取用方式**而不是快照：滚动/翻页/换任务后范围会变，
:meth:`flush` 每次提交前现取，宿主不必跟着同步。

##### `window() -> tuple[int, int] | None`

当前可见页号闭区间 ``(first, last)``。

没设 provider / provider 取不出 / 抛异常 ⇒ ``None``（"不筛"，旧宿主
兼容）；provider 明说窗口为空（``last < first``，如 ``(0, -1)``）时
**原样返回**——``flush`` 的窗口过滤自然交白卷，什么都不生成
（2026-12-17：空清单给 None 会把残留待办整批放行）。

##### `window_batch_size() -> int`

装饰器：`property`

在飞的那一批里**窗口内**的页数（没在跑/不是窗口批则 0）。

拼版成品合成据此决定要不要让路：批量出首屏（十几页）值得让，单页
重生成（拖版面后的防抖回合）不该拖慢"1 秒内看到成品"这条硬指标。

##### `refresh_window() -> None`

可见范围变了（滚动/翻页）：把新进窗口的页排进下一批。

在飞时不抢——收尾回调 :meth:`_on_done` 会按**那一刻**的窗口再补一批，
正好接上用户滚到的位置。

##### `flush() -> None`

把排队的页交给后台 worker（一批一个；在跑就等它收尾续批）。

⚠️ 设了 :meth:`set_window_provider` 时**只交窗口里**的页：窗口外的
留在 :attr:`_pending` 里，等用户滚到那儿（或翻页）再生成。这就是
"拼版首屏不必等整本 380 页"的实现方式——不是把剩下的丢掉，而是
推迟到真需要的那一刻。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `compose_page_thumb_from_files(page: dict, edge: int=256) -> QImage \| None` | 一页拼版 → **页面效果**缩略图实体（白底 QImage，从全尺寸源图合成）。 |
| `thumb_file_name(page_index: int) -> str` | 页号（0 基）→ 实体文件名：``page1.jpg`` 从第一页起数（用户口径）。 |
| `load_page_index(out_dir: Path, edge: int) -> dict[int, str]` | 读映射数据：``{页号(0基): 签名}``；没有/坏档/边长不符给空表。 |
| `write_page_index(out_dir: Path, mapping: dict[int, str], edge: int) -> bool` | 把映射数据原子落盘；失败返回 False（实体文件还在，下次重写即可）。 |

#### `compose_page_thumb_from_files(page: dict, edge: int=256) -> QImage | None`

一页拼版 → **页面效果**缩略图实体（白底 QImage，从全尺寸源图合成）。

与成品 :func:`services.imposition.compose_page` 同一条版面规则：白底 +
各图按 ``rect`` 相对 :func:`page_bounds` 外接框的比例摆放 + 外框紧裁，
只是像素密度低（最长边 ``edge``）；有 ``rotation`` 绕该项中心顺时针转
（与操作画布 ``canvas.py`` 同口径）。页内某张源图读不出来就**留白**
（半张也比空框诚实；文件真丢了签名里的指纹是 ``missing``，不会反复
重生成）。只有整页非法（没有有效项 / 外框退化）才返回 ``None``。

#### `load_page_index(out_dir: Path, edge: int) -> dict[int, str]`

读映射数据：``{页号(0基): 签名}``；没有/坏档/边长不符给空表。

``index.json`` 形如
``{"version": 1, "edge": 256, "pages": [{"page": 1, "thumb":
"page1.jpg", "signature": "..."}]}``——页号从 1 起存（人看的口径），
0 基换算只在内存里做。

---

## `desktop.components.imposition.panel`

源码：[`desktop/components/imposition/panel.py`](../../desktop/components/imposition/panel.py)

拼版控制面板——**模块二：拼版操作** 的右列（详情页控制区）。

布局：标题行（说明挂**问号按钮**）→ 状态行 → 页管理操作 → 旋转编辑区 → 底部启用开关。

⚠️ 合成进度**不放这里**（2026-12-12 用户：要与「图片去底色」一致）：
顶部流程图那个节点显示「执行中 · 37/105」，右栏底部用**同一根**细进度条
（``view/controls.py::stage_progress``）表达"到第几页"。面板里再塞一行字
就是第三份口径，反而乱。

- **旋转编辑区自动切换目标**：未选中图片时编辑整版（两张图绕公共中心旋转）；
  选中图片后，同一组滑块/输入框只编辑该图（绕图片中心旋转），切换选中图时
  角度随之回填；点空白取消选择后恢复整版编辑。
- **页管理操作**：复位本页版面、单图页「新增图片」、选中时「删除选中图片」、
  清空全部拼版。「选择拼版」入口在左侧虚线格。
- **「在流程中启用图片拼版」**复选框放面板最底部：决定第四步取图来源；独立
  拼图页等没有下游流程的宿主传 ``enable_switch=False`` 收起它。

这里只做控件与信号，所有动作都发信号交给模块二控制器处理：未选中时旋转信号
是整版增量，选中时旋转信号是单图绝对角度。

### 模块常量

| 名称 | 值 |
| --- | --- |
| ANGLE_SLIDER_SCALE | `100` |
| PANEL_DESCRIPTION | `"可选节点：流程图上画了「图片拼版」时出现在流程中，位于「图片去底色」与「PDF排版」之间。勾选下方开关后，「PDF…"` |

### `class ImpositionPanel(Card)`

「图片拼版」详情控制面板（control_stack 的第 5 页）。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(parent=None, *, enable_switch: bool=True)` | ``enable_switch=False``：收起底部「在流程中启用图片拼版」开关。 |
| `set_whole_angle(value: float) -> None` | 程序化回填整版角度（blockSignals 语义，绝不回抛增量）。 |
| `set_item_rotation(value: float \| None) -> None` | 同步当前编辑目标；有值时单图激活，``None`` 时恢复整版编辑。 |
| `set_page_available(on: bool) -> None` | 有没有可操作的拼版页：没有时旋转组件一并禁用。 |
| `set_single_page(on: bool) -> None` | 当前页是不是**单图页**：是才露出「新增图片」（两图页隐藏）。 |
| `set_enabled_checked(on: bool) -> None` | 程序化回填启用开关（blockSignals 避免回抛覆盖落盘值）。 |
| `set_status(text: str) -> None` | 状态行：当前页 + 选中槽位 + 生效与否。 |

##### `__init__(parent=None, *, enable_switch: bool=True)`

``enable_switch=False``：收起底部「在流程中启用图片拼版」开关。

开关决定任务流程第四步的取图来源，是**任务流程专属**概念；没有
下游流程的宿主（独立拼图页）传 ``False``。控件仍会构造（只是隐藏
并置为已启用），宿主无需感知属性是否存在。

---

## `desktop.components.imposition.picker.constants`

源码：[`desktop/components/imposition/picker/constants.py`](../../desktop/components/imposition/picker/constants.py)

「选择拼版」/「插入拼版」弹窗的常量：缩略图/卡片/弹窗尺寸与分批节流。

### 模块常量

| 名称 | 值 |
| --- | --- |
| CARD_HEAD | `30` |
| CARD_GAP | `12` |
| THUMB_BATCH | `6` |
| THUMB_GAP_MS | `150` |

---

## `desktop.components.imposition.picker.dialog`

源码：[`desktop/components/imposition/picker/dialog.py`](../../desktop/components/imposition/picker/dialog.py)

「选择拼版」/「插入拼版」弹窗（**模块一：选择拼版** 的 UI）。

**一个列表，没有页签**（用户 2026-11-16 定的 UI）：

- 列表里是**所有还能用的图**——上一节点传过来、还没被任何拼版页用掉的成品图，
  加上**用户自己上传过的图**（上传即复制进任务目录，之后一直是候选，删掉拼版页
  也会回到这里）。自由多选：1 张单独成一页、2 张拼成一页；点确认才把勾选的图
  按**列表顺序**成页（序号在前的进右槽，落单的单独一页）；
- 没有想要的图时点「上传图片…」或直接把图拖进窗口：上传的图排在列表末尾、
  默认勾上、**带缩略图**；同一张图可以上传多次（每次都是独立的一条候选）。

三种用法（``mode``）：

- ``"pick"``（默认）：左列「＋ 选择拼版」——确认后追加到清单末尾；
- ``"insert"``：左列右键「向前 / 向后插入拼版」——``position`` 给出默认落点
  （当前页之前/之后，弹窗里可改），确认后插到那个位置；
- ``"append"``：单图页「新增图片」——只能勾 1 张，确认按钮叫「添加」。

⚠️ **上传的图本弹窗不落盘**：它只把本地路径交回去（:meth:`chosen_items` 里
``uploaded=True``），复制进任务目录由宿主调
``services.imposition_insert.resolve_chosen`` 统一做。弹窗写任务目录会让
"取消"也留下垃圾文件，而且自测还得准备目录。

⚠️ **上传的图与缩略图都不许写进上一步的目录/清单**（用户 2026-11-16）：
复制落点是 ``<任务目录>/inserted/imposition/``（见
``services.imposition_insert.upload_dir``），那既不是 ``stages/`` 下的阶段产物，
也不与打印侧的 ``inserted/`` 混放——上一步的页面清单不会因此多出一条，
打印侧插入的图也不会混进拼版候选。

这里只做控件与信号；弹窗怎么被唤起、选完之后怎么建页落盘，见
``desktop/pages/taskdetail/imposition_pages.py``（任务流程控制器）与
``desktop/modules/imposition/page.py``（独立拼图页）。

### `class ImpositionPickerDialog(_FillMixin, _StatusMixin, FramelessDialog)`

拼版选图弹窗：**一个候选列表**（上游剩余图 + 自己上传的图）。

三种 ``mode`` 见模块 docstring。``files`` 是**候选池**（宿主按源清单顺序给：
上游还没用过的图 + 这个任务上传过、现在又没被页引用的图）。
本次新上传的图追加在后面（``uploaded=True``，确认后才由宿主复制落盘）。

**卡片网格**：一行摆好几张（列数随窗口宽度自动变），卡片 ``CARD_W×CARD_H``、
缩略图固定 ``THUMB_W×THUMB_H``（用户要求「一行好几个、选框宽一些」且
「图片要正常显示、要有文字」）。

**可缩放**（用户 2026-09-30 要求）：底座是 ``qframelesswindow.FramelessDialog``，
恢复它的最小化/最大化按钮与「双击标题栏放大/还原」；边缘还能拖拽调整大小，
网格列数跟着窗口宽度自动变。

列表顺序在前的图会被放到拼版页**右侧**（用户口径），这里按同一顺序展示，
勾选结果也按**列表顺序**返回（不是点选先后）。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(files: list, parent=None, mode: str='pick', thumb_provider=None, position: str='after', current_row: int=-1, total: int=0, auto_ignore_default: bool=False)` | — |
| `showEvent(event) -> None` | 留一条面包屑：这个弹窗是**独立顶层窗口**，崩在窗口几何计算上时 |
| `count() -> int` | 列表里的卡片数（含本次上传的图）。 |
| `checked_files() -> list[Path]` | 用户勾选的图（**按列表顺序**，不是勾选先后）。 |
| `chosen_items() -> list[dict]` | 勾选的候选（带"是不是本次上传"的标记），宿主据此决定要不要复制。 |
| `uploaded_files() -> list[Path]` | 本次上传过的图（不管勾没勾；复制落盘只看勾选的那些）。 |
| `picked_files() -> list[Path]` | — |
| `auto_mode_file() -> Path \| None` | 「从这张图片开始自动拼版」生效的那张图（不生效返回 None）。 |
| `auto_ignore_side() -> bool` | 「忽略图片左右相关性」是否生效。 |
| `auto_sequence() -> list[Path]` | 自动拼版的图片序列：从勾选那张起到**列表末尾**（列表顺序）。 |
| `position() -> str` | 插入落点（只 insert 模式有单选；其余模式恒 ``"after"``）。 |
| `toggle_card(card: _SourceCard) -> None` | 切换一张卡片的勾选（自由多选，不设上限）。 |
| `add_uploads(paths) -> None` | 把本地图片加进列表（拖放与文件框共用）。 |
| `dragEnterEvent(event) -> None` | Qt 事件覆写：拖入时校验并接受拖放。 |
| `dragMoveEvent(event) -> None` | Qt 事件覆写：拖动过程中更新落点提示。 |
| `dropEvent(event) -> None` | Qt 事件覆写：放下时处理拖入内容。 |

##### `showEvent(event) -> None`

留一条面包屑：这个弹窗是**独立顶层窗口**，崩在窗口几何计算上时
能据此判断"是不是刚开了它"（2026-11-21 排查用）。

##### `checked_files() -> list[Path]`

用户勾选的图（**按列表顺序**，不是勾选先后）。

张数不限——配对（每两张一页）由宿主做。⚠️ 同一个本地文件被上传两次时
这里会出现**两条相同路径**（那正是"同一张图多次使用"的口径），宿主
复制时会各自落成不同的文件名（见 ``services.imposition_insert``）。

##### `chosen_items() -> list[dict]`

勾选的候选（带"是不是本次上传"的标记），宿主据此决定要不要复制。

形状：``[{"path": Path, "uploaded": bool}, ...]``，顺序同 :meth:`checked_files`。

##### `auto_mode_file() -> Path | None`

「从这张图片开始自动拼版」生效的那张图（不生效返回 None）。

生效条件：勾选框被勾上、且**恰好勾了 1 张**——选项只在恰好
勾 1 张时出现（不限整幅/半幅，用户 2026-10-01 定），多选不走自动。
本次上传的图**不参与自动拼版**（它没有页号/半幅标记可依）。

##### `auto_ignore_side() -> bool`

「忽略图片左右相关性」是否生效。

前提与 :meth:`auto_mode_file` 完全一致（自动拼版本身生效 + 恰好
勾 1 张非上传图），再叠加二级勾选框被勾上；否则恒 False——宿主
据此决定走顺序配对还是常规自动拼版规则。

##### `auto_sequence() -> list[Path]`

自动拼版的图片序列：从勾选那张起到**列表末尾**（列表顺序）。

「自此之后」= 含勾选的那张本身；它之前的图片不参与（留在候选里，
之后仍可手动拼）。本次上传的图不在序列里（见 :meth:`auto_mode_file`）。

##### `add_uploads(paths) -> None`

把本地图片加进列表（拖放与文件框共用）。

⚠️ **不去重**（用户 2026-11-16：「同一张图片可以多次上传」）：每次上传
都是一个新候选键，确认后由宿主复制成 ``x.png`` / ``x-1.png``。
新上传的图默认勾上（已勾满 2 张时不再替用户做决定）。

⚠️ 加完**必须**再排一次缩略图（``_fill_thumbs``）：分批解码只由
"打开弹窗"时的那一次 ``singleShot`` 驱动，那时新卡片还不存在——不补这
一下，用户的图上来了但卡片是**空白**的（用户 2026-11-16 报的就是这个）。

---

## `desktop.components.imposition.view`

源码：[`desktop/components/imposition/view.py`](../../desktop/components/imposition/view.py)

拼版页装配控件：左列拼版页清单（模块一）+ 右区操作画布（模块二）。

本文件是**两个模块的缝合处**，只做组合与转发，不含业务：

- **模块一（选择拼版）**：左列 ``ImpositionPageList`` 与
  ``ImpositionPickerDialog``（``picker.py``）——选哪两张、拼几页；
- **模块二（拼版操作）**：``ImpositionCanvas``（``canvas.py``）——
  拖动 / 缩放拉伸 / 旋转，以及右侧 ``ImpositionPanel``（``panel.py``）。

落盘 / 合成 / 与第四步取图切换由 ``desktop/pages/taskdetail/`` 下的
拼版控制器负责（``imposition.py`` 共享基元 + 模块一/二各自的 Mixin）。

### `class ImpositionViewWidget(QWidget)`

拼版页面：左列拼版页清单 + 右区操作画布。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(parent=None)` | — |
| `resizeEvent(event) -> None` | Qt 事件覆写：尺寸变化时重算布局 / 重新缩放。 |
| `set_pages(pages: list[dict], current: int=-1) -> None` | 整批灌入拼版页；``current`` 是当前显示的下标。 |
| `set_page_thumbs(thumbs: list) -> None` | 把左列每页的缩略图贴上去（``thumbs[i]`` 对应第 i 页，可为 ``None``）。 |
| `set_thumb_at(index: int, image) -> None` | 只给**第 ``index`` 页**贴缩略图（"一张张到齐"的回填走这里）。 |
| `pages() -> list[dict]` | — |
| `release_buffers() -> None` | 离开「图片拼版」：丢掉画布与左列的所有位图（版面/页清单不动）。 |
| `restore_buffers() -> None` | 回来：按内存里的页清单重灌当前页画布（左列缩略图由宿主重喂）。 |
| `visible_page_range(margin: int=3) -> tuple[int, int] \| None` | 左列当前可见的页号闭区间（见 ``ImpositionPageList.visible_index_range``）。 |
| `set_current(index: int) -> None` | 切到某一页（-1 = 无页，画布清空）。 |
| `current_index() -> int` | — |
| `checked_pages() -> list[int]` | 左列勾选了的页下标（升序）——批量操作用。 |
| `current_items() -> list[dict]` | — |
| `selected_slot() -> int` | — |
| `update_current_items(items: list[dict]) -> None` | 把外部（面板按钮）改过的版面写回当前页并重画画布。 |
| `flush_pending() -> None` | 离开页面前的补发（拖住未松手就切走时别丢改动）。 |
| `navigate(forward: bool) -> bool` | 方向键翻页的统一入口（与各步骤主预览的 ``navigate`` 同签名）。 |
| `keyPressEvent(event) -> None` | ← / ↑ 上一页、→ / ↓ 下一页（焦点在拼版区内时的事件冒泡路径）。 |

##### `set_page_thumbs(thumbs: list) -> None`

把左列每页的缩略图贴上去（``thumbs[i]`` 对应第 i 页，可为 ``None``）。

转交给 :meth:`ImpositionPageList.set_page_thumbs`——本控件只做装配，
不自己碰条目（页条目是 ``page_list`` 的私产）。

##### `set_thumb_at(index: int, image) -> None`

只给**第 ``index`` 页**贴缩略图（"一张张到齐"的回填走这里）。

⚠️ 别用 :meth:`set_page_thumbs` 做批量回填：它会遍历**全部**条目，
而每条都要重跑一次缩放——380 张陆续到达就是 7.2 万次（用户
2026-10-06 报"拼版阶段程序卡死"）。转发见
:meth:`ImpositionPageList.set_thumb_at`。

##### `release_buffers() -> None`

离开「图片拼版」：丢掉画布与左列的所有位图（版面/页清单不动）。

画布一页只有两张大图（各几十 MB），左列每页一张缩略图——离开了就
全没人看。回来由 :meth:`_refresh_imposition_view` 按盘上版面重灌
（``canvas.set_page`` 重解码当前页、左列按缩略图实体重读），
用户看到的内容一样，只是内存清零。

⚠️ **不调 ``page_list.set_pages``**：那会重建整列条目（2000 页就是
2000 个控件）。释放只动位图，条目与滚动位置原地保留。

##### `restore_buffers() -> None`

回来：按内存里的页清单重灌当前页画布（左列缩略图由宿主重喂）。

任务详情页走 ``_refresh_imposition_view`` 整条刷新，用不到这里；
独立拼版页则在 ``showEvent`` 里调它（它自己的 ``_refresh_view`` 负责
左列缩略图，本方法只兜画布这一半）。

##### `visible_page_range(margin: int=3) -> tuple[int, int] | None`

左列当前可见的页号闭区间（见 ``ImpositionPageList.visible_index_range``）。

缩略图管理者拿它做"只生成看得见的页"的筛子（传给
``PageThumbManager.set_window_provider``）。整页清单是 ``page_list``
的私产，本方法只做转发。

##### `navigate(forward: bool) -> bool`

方向键翻页的统一入口（与各步骤主预览的 ``navigate`` 同签名）。

详情页的 ``navigate_by_arrow`` 就是照着这个方法名转发的，这里补上后
拼版步骤也有了「←/→ 翻拼版页」的语义（返回值：是否真的切了页）。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `page_step_for_key(key: int) -> int` | 方向键 → 翻页增量（``-1`` 上一页 / ``+1`` 下一页 / ``0`` 不是翻页键）。 |

---

## `desktop.components.log_panel`

源码：[`desktop/components/log_panel.py`](../../desktop/components/log_panel.py)

执行日志：底部状态条 + 点击唤出的浮层。

原来日志是页面底部一张常驻卡片——空闲时是一块空白卡占着位置，展开时又把
预览区压扁。现在拆成两层：

- **状态条**（常驻，高 28px，不画卡片底，只画一条上分隔线）：状态圆点 +
  标题 + 最近一条输出，右侧是展开按钮。整条可点，点击即唤出浮层。
  出错时圆点与摘要变红，不打开也能看到。
- **浮层**（按需）：从状态条上方升起，盖在预览区下缘而**不挤压**布局，内含
  完整日志（等宽字体，方便看堆栈与路径）。「清空日志」**悬浮**在日志区
  右下角、不占布局空间（用户 2026-12-01）。Esc、点击浮层外或再点状态条关闭。

浮层是状态条父控件（详情页）的子控件，因此只在首次打开时才挂到页面上，
并随状态条的位置/尺寸重排。

### 模块常量

| 名称 | 值 |
| --- | --- |
| BAR_HEIGHT | `28` |
| POPUP_HEIGHT | `260` |
| POPUP_GAP | `6` |
| POPUP_MIN_HEIGHT | `140` |

### `class LogPanel(QWidget)`

执行日志状态条：一行摘要，点击唤出日志浮层。

``log_view`` 属性指向浮层里的 QTextEdit，页面各处沿用既有的
``self.log_view.append(...)`` 调用方式，无需改动调用点。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(parent=None)` | 构建状态条外观与（尚未挂到页面上的）日志浮层。 |
| `set_task_dir_action(button) -> None` | 把宿主做好的「打开任务目录」按钮摆到状态条**最右端**（右下角）。 |
| `toggle() -> None` | 在展开 / 收起之间切换（取反当前状态）。 |
| `set_expanded(expanded: bool) -> None` | 展开或收起日志浮层，并同步箭头方向与状态条摘要。 |
| `eventFilter(obj, event) -> bool` | 浮层打开期间：Esc 或点击浮层/状态条之外的任意位置即收起。 |
| `mouseReleaseEvent(event) -> None` | 点击状态条空白处即可唤出 / 收起浮层。 |
| `resizeEvent(event) -> None` | Qt 事件覆写：尺寸变化时重算布局 / 重新缩放。 |
| `moveEvent(event) -> None` | — |
| `paintEvent(event) -> None` | 画一条上分隔线与状态圆点（不画卡片底，比整张卡片轻）。 |

##### `set_task_dir_action(button) -> None`

把宿主做好的「打开任务目录」按钮摆到状态条**最右端**（右下角）。

⚠️ **在尺寸计算前设进去**：状态条是 ``setFixedHeight(BAR_HEIGHT)`` 的
固定高控件，布局在 ``show`` 时才算；按钮晚一步挂进来虽然也显示得下，
但自测里"它在不在、在哪"的几何断言会读到未生效的布局。宿主应在
构造完面板后立刻调本方法。

##### `set_expanded(expanded: bool) -> None`

展开或收起日志浮层，并同步箭头方向与状态条摘要。

展开时把浮层挂到页面、定位到状态条正上方并显示，同时滚到底部；
收起时仅隐藏浮层（日志内容保留）。

##### `eventFilter(obj, event) -> bool`

浮层打开期间：Esc 或点击浮层/状态条之外的任意位置即收起。

⚠️ 判"在不在浮层里"用的是 :meth:`_overlay_hit`（**带 z 序**）而不是裸几何：
被别的兄弟控件盖住时，点那儿按"点在浮层外"处理 —— 收起浮层，而不是
一声不响地把点击吞掉（那正是"× 点不动"给人的观感）。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `apply_log_view_style(view: QTextEdit) -> None` | 给日志文本域套上"浅底内嵌字段"样式。 |

#### `apply_log_view_style(view: QTextEdit) -> None`

给日志文本域套上"浅底内嵌字段"样式。

样式必须设在控件自身、而不是写进 `style.py` 的全局 QSS：
qfluentwidgets 的 `TextEdit` 在构造时会给控件设置自己的样式表，而控件级
样式表的优先级高于应用级，写在全局 QSS 里的 `#logView` 规则会被它盖掉
（实测底色始终是白的、描边也不生效）。

---

## `desktop.components.missing_source_prompt`

源码：[`desktop/components/missing_source_prompt.py`](../../desktop/components/missing_source_prompt.py)

**「该上传 PDF 了」提示层**：遮住内容区、留页头与操作按钮可用。

## 为什么不用 qfluentwidgets 的 ``MessageBox``（用户 2026-10-06）

用户看到的是：**遮罩只盖住页面左上角一小块**，流程条（步骤条）没被盖住，
而右上角的操作按钮又在遮罩之外。三条要求：遮罩完整、盖住流程条、**按钮留在
遮罩之上**。

根因在库里：``MaskDialogBase.__init__`` 里那句
``self.setGeometry(0, 0, parent.width(), parent.height())`` **只在构造那一刻取
一次**父控件尺寸。任务详情页刚被切到页面栈里时布局还没定，遮罩就按那个临时
尺寸铺好，之后**再也不跟随后续 resize**（`resizeEvent` 只调整自己的
``windowMask``，不会重算 dialog 的 geometry）——于是就留了那一小块。

但即便把尺寸修对，``MessageBox`` 也满足不了后两条：

1. 它铺满 **parent**（详情页），**没法只盖内容区、留页头**；
2. 它是**模态**的（``exec()``），模态会拦截父窗口内**所有**其它控件的事件——
   按钮就算靠 ``raise_()`` 画在遮罩之上，**也点不动**。

所以这个组件自己搭：遮罩盖「步骤条及其以下」，页头（任务名、红字提示、右上角
那排操作按钮）**留在遮罩之上、照常可点**；整体**非模态**（用 ``show()`` 而非
``exec()``），用户可以一边看提示一边直接点右上角的 PDF 按钮去上传。

## 层次

::

    ┌────────────────────────────────────────────┐
    │ 页头：任务名 / 红字提示 / [改名][流程][图片][目录]│ ← 留在遮罩之上，可点
    ├────────────────────────────────────────────┤
    │ ▓▓▓▓▓▓▓▓▓▓▓▓▓▓ 遮罩（半透明变暗）▓▓▓▓▓▓▓▓▓ │
    │        ┌─────��──────────────────┐          │
    │        │ 提示卡片（居中偏上）      │          │
    │        │ [稍后再说] [选择图片目录]  │          │
    │        └────────────────────────┘          │
    │ 步骤条 / 预览区 / 参数列 / 日志                │ ← 全被盖住、点不到
    └────────────────────────────────────────────┘

⚠️ **点遮罩空白处不关提示**（只是把它吃掉）：用户点内容区多半是**想按某个
按钮**，若那时把提示关掉，他会看到"提示没了、但我想按的那个按钮没反应"——
比"点了没反应"更让人困惑。想关就点卡片上的「稍后再说」，两条路都清楚。
（qfluentwidgets 的 ``MaskDialogBase`` 也是这个默认值：
``self._isClosableOnMaskClicked = False``。）

## 两种「缺输入」（用户 2026-10-06）

提示层**不只服务"缺 PDF"**，还有"**缺入口图片**"——自定义流程把「检测版框」
之类**不吃 PDF** 的步骤放在第一位时（``stages/input/`` 是它的输入，见
:func:`desktop.steps.ports.resolve_input_with_entry`），用户该被告知的是
"往输入目录放图 / 插图"，而不是"去补 PDF"。所以文案与图标都由宿主
:meth:`configure` 传进来，**组件自己不含任何"缺 PDF"的假设**。

### 模块常量

| 名称 | 值 |
| --- | --- |
| CARD_TOP_RATIO | `0.12` |
| CARD_WIDTH | `420` |

### `class MissingSourcePrompt(QWidget)`

「这个任务还没有源文件」的页内提示层（**非模态**）。

:param parent: 任务详情页（提示层作为它的子控件铺在内容区上）。
:param area_top_fn: 无参可调用，返回要遮盖区域的**上沿 y**（页内坐标）。
    由宿主给出（步骤条的上沿）——组件自己不知道宿主怎么排的版。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(parent, area_top_fn, **content)` | — |
| `configure(**content) -> None` | 改文案（宿主在 :meth:`show_prompt` 之前调）。 |
| `card_host_center() -> None` | 把卡片摆好：宽度固定、**高度按换行后的实际需要**、水平居中偏上。 |
| `show_prompt() -> None` | 显示并重铺（每次显示前都重铺，尺寸可能早变了）。 |
| `dismiss() -> None` | 「稍后再说」/ 点遮罩：收掉提示层并通知宿主。 |
| `mousePressEvent(event) -> None` | 遮罩把点击**吃掉**（不关提示，也不透给底下的控件）。 |
| `eventFilter(watched, event) -> bool` | 卡片**空白处**的按下/拖动/抬起；按钮与文字一概不碰。 |

##### `configure(**content) -> None`

改文案（宿主在 :meth:`show_prompt` 之前调）。

⚠️ 组件**不持有**任何"缺 PDF"的假设——两种缺输入（缺 PDF / 缺入口图片）
的说法完全不同，写死一份就必然有一半场景在说错话。
⚠️ 改完必须让卡片**重新按宽度算高度**：正文长度变了，高度会变，
旧高度会把文字裁掉（用户报过"文字显示不完整"）。

##### `card_host_center() -> None`

把卡片摆好：宽度固定、**高度按换行后的实际需要**、水平居中偏上。

⚠️⚠️ 高度**必须用 ``heightForWidth``**，不能用 ``sizeHint``/``adjustSize``：
正文是 ``setWordWrap(True)`` 的标签，``sizeHint`` 给的是**未换行**的
高度，按它摆卡片 ⇒ 文字被裁掉一截（用户截图：第二段只露上半行）。
实测差 30px（181 vs 211）。

⚠️ 也别再套一层"装卡片的中层容器 + addStretch"：带 stretch 的布局
``sizeHint`` 更算不准，第一版就这样把卡片压成一条 20px 的白条。

##### `mousePressEvent(event) -> None`

遮罩把点击**吃掉**（不关提示，也不透给底下的控件）。

⚠️ 为什么不"点遮罩 = 稍后再说"：用户点内容区通常是**想按某个按钮**，
那里把提示关掉会造成"提示没了、按钮也没反应"——比单纯"点了没反应"
更让人困惑（他以为自己已经关掉了提示，于是又点一次）。关提示只有
卡片上那一个入口（「稍后再说」），语义单一不歧义。

##### `eventFilter(watched, event) -> bool`

卡片**空白处**的按下/拖动/抬起；按钮与文字一概不碰。

⚠️⚠️ **绝不能把过滤器装到按钮上再吞所有 MouseButtonPress**（我第一版
这么干，结果「现在选择」「稍后再说」两个按钮**点了没反应**——事件在
到达按钮之前就被自己的过滤器吃掉了，``QAbstractButton`` 收不到
press 就不可能发 clicked）。现在只在 ``self.card`` 上按**空白处**
（``childAt`` 为空——QLabel 默认忽略鼠标，事件会落到卡片）才接管，
用于拖动；按钮上的事件原样放行。

吞掉空白处的按下还有一个作用：不让它冒到遮罩去（遮罩的
``mousePressEvent`` 只 ``accept``，不会关提示，但也不该让卡片区
的按下看起来像"按在遮罩上"）。

---

## `desktop.components.page_nav`

源码：[`desktop/components/page_nav.py`](../../desktop/components/page_nav.py)

页码切换控件：上一页 / 下一页（图片拼版与各步骤预览共用）。

用户 2026-12-28：「所有步骤右下角要有 页码切换上一页下一页，跟 图片拼版
一样的组件」。两按钮的图标、文案、提示与启用规则（首页禁用上一页、末页
禁用下一页）只在 :class:`PageNav` 实现一次；步骤预览用
:func:`bind_strip_navigation` 把它接到左侧缩略图条上，图片拼版自己管状态。

### `class PageNav(QWidget)`

「上一页 / 下一页」两按钮；只发 ``step_requested(delta)``，不碰业务。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(parent=None, *, noun: str='')` | ``noun``：提示语里的对象（拼版传「拼版」，步骤预览不传）。 |
| `set_state(current: int, total: int) -> None` | 更新当前页（0-based，-1 = 无页）与总页数，并刷新按钮启用态。 |
| `current() -> int` | 当前页下标（0-based，-1 = 无页）。 |
| `total() -> int` | 总页数。 |

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `bind_strip_navigation(nav: PageNav, strip, total_provider) -> None` | 把 ``PageNav`` 绑到左侧缩略图条（``ThumbStrip``）上。 |

#### `bind_strip_navigation(nav: PageNav, strip, total_provider) -> None`

把 ``PageNav`` 绑到左侧缩略图条（``ThumbStrip``）上。

按钮点一下走 ``strip.navigate(forward)`` —— 与键盘方向键同一条路；
启用态跟着「当前行 + 真实页数」走。除了 ``currentRowChanged``，还要
监听 model 的增删/重置（列表换了一批、清空、删除条目都会改总页数），
以及 ``order_changed``（打印列表删除/拖动后缓存才同步完）。

---

## `desktop.components.pagination`

源码：[`desktop/components/pagination.py`](../../desktop/components/pagination.py)

分页控件：纯计算 Pager + Qt 控件 Pagination。

拆成两层的理由和项目里其它地方一样：**几何/数值计算不要和渲染混在一起**。
``Pager`` 不 import Qt，能直接在自测里当普通对象断言（切片区间、页码钳制、
末页删空后的回退）；``Pagination`` 只负责把 Pager 的状态画出来、把点击翻译
成 ``set_page`` 调用。

页码一律 **1-based**——直接显示在界面上的东西就跟人看到的保持一致，
0-based 只在内部切片时用一次（``_offset``）。

### `class Pager`

分页状态与派生量（不可变，改页码/每页条数就换一个新实例）。

total      总条数（**过滤后**的条数，不是全量）
page_size  每页条数
page       当前页码，1-based；越界会在读取时被钳制

#### 方法

| 方法 | 说明 |
| --- | --- |
| `total_pages() -> int` | 总页数；0 条时也是 1 页（界面上显示「第 1 / 1 页」比「第 1 / 0 页」自然）。 |
| `clamped_page() -> int` | 钳制到 [1, total_pages] 的页码。 |
| `slice_bounds() -> tuple[int, int]` | 当前页在整表里的 [start, end) 下标区间（左闭右开，直接喂 list 切片）。 |
| `page_slice(items: list) -> list` | 取当前页的切片；越界页码已钳制，不会返回空页。 |
| `with_page(page: int) -> 'Pager'` | — |
| `with_page_size(page_size: int) -> 'Pager'` | 换每页条数：页码按比例换算，尽量停在原来看到的那一条附近。 |
| `with_total(total: int) -> 'Pager'` | — |

##### `clamped_page() -> int`

装饰器：`property`

钳制到 [1, total_pages] 的页码。

⚠️ 必须每次读都用这个值：删掉末页最后一条、或搜索后结果变少，
当前页码就会越界，读原始 page 会切出空列表、界面变成空白页。

##### `with_page_size(page_size: int) -> 'Pager'`

换每页条数：页码按比例换算，尽量停在原来看到的那一条附近。

不这么换算的话，从第 3 页（每页 10 条）切到每页 50 条会直接跳到第 3 页
的第 101~150 条，用户感觉列表「乱跳」。换算后落在第 1 页第 21~50 条。

### `class Pagination(QWidget)`

分页条：总数 + 每页条数 + 上/下一页 + 页码。

只做展示与事件转发，**不持有数据**：宿主页面把算好的 Pager 传进来，
用户操作时由本控件算出新页码并通过 ``changed`` 抛回去，宿主再重算并
``set_pager`` 刷新。这样「过滤 → 分页 → 渲染」只有一条数据流向。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(page_size: int=DEFAULT_PAGE_SIZE, parent=None, *, size_selector: bool=True)` | ``size_selector=False``：**不给**"每页 N 条"下拉（条数是既定规格时用， |
| `pager() -> Pager` | — |
| `set_pager(pager: Pager) -> None` | 用新的分页状态刷新显示（宿主算完过滤/切片后调它）。 |
| `set_visible_for(total: int) -> None` | 总数为 0 时隐藏（配合空状态卡片，避免「共 0 条 第 1/1 页」的噪音）。 |

##### `__init__(page_size: int=DEFAULT_PAGE_SIZE, parent=None, *, size_selector: bool=True)`

``size_selector=False``：**不给**"每页 N 条"下拉（条数是既定规格时用，
例如创建页的子任务表格——那里最多 10 行/页，让人改成 50 会直接把表格
撑成 50 行高）。只影响外观，``page_size_changed`` 照旧存在。

---

## `desktop.components.panels.base`

源码：[`desktop/components/panels/base.py`](../../desktop/components/panels/base.py)

阶段控制面板基类：标题 + 问号帮助按钮 + 参数表单骨架。

阶段说明（description）不再平铺在标题下方占高度，改由标题右侧的问号按钮
承载：hover 弹 qfluentwidgets 的 ToolTip 气泡，点击弹 Flyout（内容自动换行）。
按钮本体是公共控件 ``desktop.ui.widgets.HelpButton``（「图片拼版」面板同款）。

### `class StagePanel(QWidget)`

阶段控制面板：标题（含问号帮助按钮）+ 参数表单。子类实现 _build_form/get_args。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(parent=None)` | 构建面板骨架：标题行 + 参数表单容器。 |
| `mark_params_edited() -> None` | 补一次"用户改了参数"通知——给**按钮**这类不经过控件信号的入口用。 |
| `build_form() -> QWidget` | 参数表单容器：统一装进透明滚动区，窗口过矮时出滚动条而非压扁表单。 |
| `get_args() -> dict` | 从表单收集该阶段参数（不含 input/output/clean）。 |
| `apply_args(parameters: dict) -> None` | 把一次历史执行/暂存的参数回填到表单（多余键忽略）。 |
| `reset_to_default() -> None` | 恢复控件初始默认值。 |

##### `__init__(parent=None)`

构建面板骨架：标题行 + 参数表单容器。

title 来自子类类属性；description 不再平铺占高度，改挂在标题右侧
问号按钮上（hover 出 ToolTip 气泡、点击出 Flyout）。随后调用
build_form 生成子类表单并**吃满剩余垂直空间**（stretch=1），最后
统一把表单里输入控件的信号接到 ``param_edited``（供参数暂存）。

⚠️ 表单滚动区必须 ``stretch=1``，**不能**在它后面再 ``addStretch()``：
留 stretch 的话，卡片越高、漏给 stretch 的空白越多，而滚动区仍被
压在 sizeHint 附近——高分屏（字体逻辑高度更大）下表单自然高度一
超过这个被压小的视口，就出现"底部一大段空白、表单却还要滚动"的怪相
（用户 2026-11-16 报，离屏实测 spacer 吃掉 521px、scroll 只拿到 521px）。
滚动区吃满后：视口 ≥ 表单自然高时无滚动条；窗口矮时照常滚动。

##### `mark_params_edited() -> None`

补一次"用户改了参数"通知——给**按钮**这类不经过控件信号的入口用。

例：「恢复默认」是把默认值 set 回控件（走 ``_apply_args``），信号会被
``_applying`` 挡掉，但用户确实改动了参数，得让宿主把新值暂存下来。

##### `build_form() -> QWidget`

参数表单容器：统一装进透明滚动区，窗口过矮时出滚动条而非压扁表单。

控制卡片把剩余高度分给 QStackedWidget，窗口一矮表单行就被压得错位
（rembg 的复选框会挤进表单行、说明与行间距被吞掉）。滚动区让表单
始终保持自然高度，高度不足时纵向滚动。print 面板自带分区滚动区，
整体覆盖本方法，不受影响。

##### `reset_to_default() -> None`

恢复控件初始默认值。

各子类的 ``_apply_args`` 对缺失键都取自身默认值，因此传空字典
即可复位——用于切换任务时清掉上一个任务残留的手改参数。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `default_for(parameters: dict, defaults: dict, key: str) -> Any` | 取回填值：``parameters`` 里有且**不为 None** 时用它，否则回落 ``defaults[key]``。 |

#### `default_for(parameters: dict, defaults: dict, key: str) -> Any`

取回填值：``parameters`` 里有且**不为 None** 时用它，否则回落 ``defaults[key]``。

⚠️ 不能写成 ``parameters.get(key, defaults[key])``——历史配置里存着
``{"dpi": null}`` 时，``get`` 会返回 ``None``，兜底**永不生效**，直接
``setValue(None)`` 就崩（这是本仓库反复踩到的 None 默认值陷阱）。
也不能写成 ``parameters.get(key) or ...``——布尔键的合法值 ``False``
与数值键的合法值 ``0`` 会被误判成"没值"而回落到默认。

---

## `desktop.components.panels.detect_panel`

源码：[`desktop/components/panels/detect_panel.py`](../../desktop/components/panels/detect_panel.py)

检测版框（detect）阶段面板：识别方式 + 人工干预，**没有 area 参数**。

2026-11-16 口径（用户）：

> 一. 「保留框外空白」功能去除
> 二. 改成「识别版框模式」：自动识别 / 人工标注 两种模式
> 三. 「检测本页」这个功能去除（检测只走底部「检测版框」/ 主按钮那条批处理）

两种模式的分岔**只有一件事：调不调 YOLO**。

- **自动识别**（``mode="auto"``，默认）：主按钮「检测版框」照旧跑 YOLO 出框；
  预览区仍然可以手动画框/拖框改结果；
- **人工标注**（``mode="manual"``）：**完全不调 YOLO**——底部不显示「检测文本
  框」，用户自己在每一页画框；
  另外提供「自动使用上一个版框标注」（默认勾选）：切到一个**还没有任何标注**
  的页面时，把上一个页面的框带过来（已经标注过的页不受影响）。

两种模式共用同一个收尾动作「提交本次任务」（把框裁成图交给下一步）；人工标注
点它时会先检查有没有漏标注的页（见 ``pages/taskdetail/submit.py``）。

两段之间是**自动排版**（用户 2026-12-01）：「自动使用上一个版框标注」只在
人工标注下出现，自动识别下整行收起、不留空行——两段距离随内容走，不再
固定占位（自动识别下中间不再有大片空白）。

### `class DetectPanel(StagePanel)`

检测版框阶段面板：识别方式 + 人工修正框。

**人工干预**（用户 2026-09-29 定）：框的类型是**框自己的属性**，不随
"还剩几个框"变化——

- 半幅页的左右由**框的中心位置**决定，拖动跨过中线会自动换边；
- 「整幅」由用户在本面板显式选择，选过之后无论怎么移动/缩放都是整幅；
- 整幅与左右半幅互斥，且整幅一页只能有一个框（宿主负责提示与拦截）。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `get_args() -> dict` | 本步骤的参数：``mode``（识别方式）与 ``reuse_prev``（沿用上一页标注）。 |
| `is_applying() -> bool` | 当前是不是**程序化回填**（历史/暂存/换任务），而不是用户点击。 |
| `is_manual() -> bool` | 当前是不是「人工标注」模式。 |
| `set_box_selection(index: int, kind: str) -> None` | 回填「选中框类型」控件：``index < 0``（无选中）时三段都不高亮。 |

##### `get_args() -> dict`

本步骤的参数：``mode``（识别方式）与 ``reuse_prev``（沿用上一页标注）。

两者都是**任务级**参数（不是系统级）：随本任务的参数落盘在
``tasks/<任务号>/ui.json`` 下（``store.save_detect_mode`` /
``save_detect_reuse_prev``），任务 A 设成人工标注不会影响任务 B；
新任务没有记录时回到内置默认（自动识别 + 沿用上一页）。

⚠️ 它们**不影响检测结果本身**（框一直在 ``boxes.json`` 里）：
``mode`` 只决定调不调 YOLO，``reuse_prev`` 只决定切页时要不要带框。

##### `is_applying() -> bool`

当前是不是**程序化回填**（历史/暂存/换任务），而不是用户点击。

宿主用它决定"要不要把这个值写进 ``tasks/<id>/ui.json``"：回填本身来自
那份记录（或历史），再写回去只会多一次无意义的落盘，还会在"先复位再
回填"的时序里短暂写错一次。

##### `set_box_selection(index: int, kind: str) -> None`

回填「选中框类型」控件：``index < 0``（无选中）时三段都不高亮。

``set_current`` 是程序化切换、**不发** ``current_changed``，因此不会
反过来再触发一次类型切换（否则会自我递归）。

未选中框时三段仍保持可点：点类型即"选中该类型的框"（用户要求 6）。

---

## `desktop.components.panels.extract_panel`

源码：[`desktop/components/panels/extract_panel.py`](../../desktop/components/panels/extract_panel.py)

提取图片阶段面板。

### `class ExtractPanel(StagePanel)`

提取图片阶段面板：设置缩放、目标 DPI、格式与页码范围。

extract 阶段把源 PDF 每页渲染为图片；参数经 get_args 收集后由 runner
写入子进程配置，input/output 由系统接管。默认值统一取
``params_spec.DEFAULTS["extract"]``（控件初值与回填兜底同一份）。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `get_args() -> dict` | 收集提取参数：zoom/dpi/ext/pages（不含 input/output）。 |

##### `get_args() -> dict`

收集提取参数：zoom/dpi/ext/pages（不含 input/output）。

pages 留空表示全部页；非法页码由 runner 在取参时以 ValueError 拦截。
dpi 默认 300，是**整页渲染**的 DPI 下限（内嵌图路径不生效）。
ext 走下拉的 itemData（桌面只有 jpg/png，见 ``params_spec.EXTRACT_EXTS``）。

⚠️ ``quick`` 不再暴露在界面上（用户 2026-10-24）：zoom=1 时由脚本
自动判断「纯扫描页才直取内嵌图」，有文字/矢量/注释等可见内容就整页
渲染。命令行仍保留 ``--no-quick`` 作为强制整页渲染的逃生口。

---

## `desktop.components.panels.params_spec`

源码：[`desktop/components/panels/params_spec.py`](../../desktop/components/panels/params_spec.py)

desktop 各阶段面板的**默认参数**集中定义（唯一事实来源）。

面板散着写默认值会漂移：同一个参数在「构建控件初值」「``_apply_args`` 缺省
兜底」「``reset_to_default``」三处各写一遍，改一处漏两处（`page_number_font_size`
就曾出现「兜底 12 / 默认 18」两套值）。这里按阶段收成一张表，各消费方统一取用：

1. ``DEFAULTS[stage]`` —— 面板 ``_apply_args()`` 的缺键兜底与控件初值；
2. ``StagePanel.reset_to_default()`` —— 复位到本表；
3. 表单下拉的「中文显示 ↔ 参数值」候选表也在此登记。

## 与 core.command_spec 的关系

``core/command_spec.py`` 是**命令行**参数的唯一事实来源，本模块是**桌面表单**的
那一份。两者刻意分开：CLI 的 print 默认是「空表单」（不打印标题、pdf_name=None），
而桌面表单打开就该是一份能直接出 PDF 的配置（有书名、有页码）。print 段的差异
由 ``core.command_spec.PRINT_FORM_DEFAULTS`` 显式表达，这里直接引用，不再抄一份。

其余阶段（extract/detect/rembg）桌面与 CLI 语义一致，因此**以 command_spec 的
defaults 为底**，只覆盖表单侧特有的键（如 ``pages`` 表单里是空串而非 None），
见各表的 ``_base`` 调用。这样 CLI 改默认值时桌面自动跟随，不会再出现两份值。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `stage_defaults(stage: str) -> dict` | 取某阶段的默认参数（副本，可安全改写）。 |
| `default_value(stage: str, key: str, fallback=None)` | 取某阶段某键的默认值；未登记时返回 ``fallback``。 |

#### `default_value(stage: str, key: str, fallback=None)`

取某阶段某键的默认值；未登记时返回 ``fallback``。

⚠️ 默认值可能是 ``None``（如 print 的 ``title_margins``），这里**不做**
``or`` 兜底——调用方要区分「默认就是 None」与「没登记」。

---

## `desktop.components.panels.print_form`

源码：[`desktop/components/panels/print_form.py`](../../desktop/components/panels/print_form.py)

PDF排版（print）阶段的表单构建 Mixin：编排、通用控件工厂、节点表、焦点策略。

本类是**编排层**，按依赖从少到多继承三个专职 Mixin：

* :mod:`desktop.components.panels.print_text_layout` —— 「位置/文字方向」固定取值
* :mod:`desktop.components.panels.print_inset` —— 「距页边」控件组
* :mod:`desktop.components.panels.print_sections` —— 五个分区的控件

参数定义/解析见 print_params.py，面板状态见 print_panel.py。

⚠️ 拆分只改**代码落在哪个文件**，不改任何行为：四个类的成员名对外一律从
``PrintFormMixin`` 可见（``PrintPanel`` 只继承它一个），
``tests/selftests/printing/print_form_split.py`` 钉住这条不变量。

### `class PrintFormMixin(PrintSectionsMixin, PrintTextLayoutMixin)`

print 面板的表单构建（由 PrintPanel 继承）。

MRO：``PrintFormMixin → PrintSectionsMixin → PrintInsetMixin →
PrintTextLayoutMixin``。前三者都只依赖 ``self`` 上的成员，最终由
``PrintPanel(PrintFormMixin, StagePanel)`` 线性化到 ``StagePanel``
提供的 ``_add_row`` 等基础能力。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `build_form() -> QWidget` | 构建 print 面板表单：滚动区 + 各分区控件 + 节点表。 |

##### `build_form() -> QWidget`

构建 print 面板表单：滚动区 + 各分区控件 + 节点表。

用 ScrollArea 承载全部分区（输出/边距/标题/页码/过滤），顶部放恢复
默认配置/放弃修改按钮，构建后连接 pdf_name 与 title 联动信号；焦点策略延后到
面板 __init__ 末尾统一设置。

---

## `desktop.components.panels.print_inset`

源码：[`desktop/components/panels/print_inset.py`](../../desktop/components/panels/print_inset.py)

「距页边」控件组：标题 / 页码两段文字各自的两行输入框。

从 ``print_form.PrintFormMixin`` 拆出。这一段是**完整内聚**的一块：
造控件 → 加行 → 取值 → 回填 → 刷新释义，都只围着 ``block`` 字典转。

* 依赖：`self._add_row`（``base.StagePanel``）、
  `self._title_inset` / `self._page_number_inset`（由 ``print_sections`` 创建）
* 被依赖：``PrintSectionsMixin``（造行）、``PrintPanel``（取值 / 回填）

⚠️ **拆出后仍然靠 `self._xxx` 共享状态**——这是 Mixin 拆分的固有代价，
不要为了"看起来独立"去加构造参数：面板的 MRO 是线性的，共享 self
反而是这里最简单正确的做法。共享点全部登记在
``tests/selftests/printing/print_form_split.py`` 的白名单里。

### `class PrintInsetMixin`

print 面板「距页边」控件组（由 PrintFormMixin 继承）。

---

## `desktop.components.panels.print_nodes`

源码：[`desktop/components/panels/print_nodes.py`](../../desktop/components/panels/print_nodes.py)

标题切换节点列表：不用表格，高度完全由内容撑开。

原来的做法是 QTableWidget：表格必须有表头 + 固定高度，行数超过上限就只能
靠内部滚动条兜住，于是「高度自适应」永远是人工算出来的常量组合，控件高度
随主题/DPI 一变就被压扁或裁掉。

这里换成 QVBoxLayout 逐行堆叠的普通控件：
- 行数增加 → 容器 sizeHint 自然变大，不需要任何高度计算；
- 行数再多也不会出现内部滚动条（外层面板的 ScrollArea 统一滚动）；
- 每行自带删除按钮，不再依赖「选中行」这种表格语义；
- 行内控件的真实高度就是行高，不存在被行高挤压的可能。

### 模块常量

| 名称 | 值 |
| --- | --- |
| PAGE_MIN | `1` |
| PAGE_MAX | `100000` |
| _SPIN_W | `120` |
| _SIDE_W | `76` |
| _DEL_W | `30` |
| _GAP | `6` |

### `class NodeRow(QWidget)`

一个标题切换节点：触发页码 + 标题 + 侧别 + 删除按钮。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(page: int=1, title: str='', side: str='left', parent=None)` | 构造一个标题切换节点行：页码 + 标题 + 侧别 + 删除按钮。 |
| `value() -> list \| None` | 收集本行配置；标题为空返回 None（该行忽略）。 |

##### `__init__(page: int=1, title: str='', side: str='left', parent=None)`

构造一个标题切换节点行：页码 + 标题 + 侧别 + 删除按钮。

用 QHBoxLayout 横向排布，各行自带删除按钮；removeRequested 在点击
删除时带上本行自身，标题空行在收集时被忽略。

### `class NodeListWidget(QWidget)`

节点行容器：行数决定高度，无表头、无内部滚动条。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(parent=None)` | 构造节点容器：QVBoxLayout 逐行堆叠，默认显示空态提示。 |
| `count() -> int` | 返回当前节点行数量。 |
| `rows() -> list[NodeRow]` | 返回节点行副本（防止外部直接改内部列表）。 |
| `collect() -> list` | 按行序收集节点配置，空标题行忽略。 |
| `add_row(page: int=1, title: str='', side: str='left') -> NodeRow` | 新增一行节点并刷新空态与高度；插入后发出 changed。 |
| `remove_row(row: NodeRow) -> None` | 移除指定行：解绑布局、删除对象并刷新空态与高度。 |
| `clear() -> None` | 清空所有节点行。 |

##### `add_row(page: int=1, title: str='', side: str='left') -> NodeRow`

新增一行节点并刷新空态与高度；插入后发出 changed。

行写入 QVBoxLayout 使容器高度随行数自适应；新行显式 show 并通知父级
重算几何（已显示时布局会跳过隐藏项），空态提示在首行出现时隐藏。

##### `remove_row(row: NodeRow) -> None`

移除指定行：解绑布局、删除对象并刷新空态与高度。

行不在列表中则忽略；移除后重新显示空态提示（无行时）并通知父级重算
几何，最后发出 changed 让面板同步配置。

---

## `desktop.components.panels.print_panel`

源码：[`desktop/components/panels/print_panel.py`](../../desktop/components/panels/print_panel.py)

PDF排版（print）阶段面板：表单状态（取值/回填/重置）。

表单控件构建见 print_form.py，参数解析见 print_params.py，
默认值统一取 params_spec.DEFAULTS["print"]。
input/output/workers/clean 由系统管理，不出现在表单中。

### `class PrintPanel(PrintFormMixin, StagePanel)`

PDF排版阶段面板：纸张/边距/标题/页码等参数与状态。

input/output/workers/clean 由系统管理；表单构建见 print_form，取值/
回填/重置等状态见本类（含标题切换节点与 pdf_name/title 联动）。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(parent=None)` | 构建 print 面板：设滚动拉伸、联动标志并复位到默认。 |
| `set_source_defaults(source_stem: str) -> None` | 切换任务时调用：以源 PDF 名派生默认值并重置表单。 |
| `set_upstream_border(border) -> None` | 写入上游（第三步 rembg/crop）border，并刷新通用边距默认值显示。 |
| `reset_to_default() -> None` | 恢复为该面板的内置默认参数（不依赖任何历史执行）。 |
| `reset_edits() -> None` | 撤销本次修改：恢复到最近一次执行的参数。 |
| `mark_applied(parameters: dict) -> None` | 记录最近一次执行使用的参数（供「放弃本次修改」恢复）。 |
| `set_inset(which: str, values) -> None` | 程序化设置某段文字的「距页边」（which=title / page_number）。 |
| `inset(which: str) -> list \| None` | 读当前「距页边」：``[上,右,下,左]``；未勾选"自定义"时是 None。 |
| `get_args() -> dict` | 收集 PDF 生成参数（校验颜色/边距，缺省回落内置默认）。 |

##### `__init__(parent=None)`

构建 print 面板：设滚动拉伸、联动标志并复位到默认。

基类 __init__ 构建滚动表单后，这里开启标题/说明换行、初始化
pdf_name 联动标志、记录最近应用参数占位，并调 reset_to_default 复位。

##### `set_source_defaults(source_stem: str) -> None`

切换任务时调用：以源 PDF 名派生默认值并重置表单。

- PDF 文件名：xxx.pdf → xxx[重制].pdf
- 古籍名称（标题文本）：xxx
有历史执行记录时，进入第四步仍会回填最近一次配置，覆盖此默认值。

##### `set_upstream_border(border) -> None`

写入上游（第三步 rembg/crop）border，并刷新通用边距默认值显示。

仅当用户尚未手动改过通用边距时，才把表单里的边距默认值同步为级联
结果（上游非 0 → 0，否则 20），让用户「看见」默认值已变化；
用户一旦手动改过，上游 border 变化不再覆盖其选择。

##### `reset_edits() -> None`

撤销本次修改：恢复到最近一次执行的参数。

与 reset_to_default（恢复内置默认）不同，本方法回到 mark_applied
记录的上一轮执行参数；若从未执行过则退化为恢复默认。

##### `set_inset(which: str, values) -> None`

程序化设置某段文字的「距页边」（which=title / page_number）。

values = [上,右,下,左]（mm）表示启用并填值；None 表示不启用（老行为）。

##### `get_args() -> dict`

收集 PDF 生成参数（校验颜色/边距，缺省回落内置默认）。

input/output/workers/clean 不在此列；颜色或边距非法会抛 ValueError
阻止执行；title_switch_nodes 取节点行。
⚠️ skip_pages 已从桌面表单删除（2026-11-16），get_args 不再导出它
（历史参数里残留的键也不会被带进新执行）；命令行仍可用 --skip-pages。

---

## `desktop.components.panels.print_params`

源码：[`desktop/components/panels/print_params.py`](../../desktop/components/panels/print_params.py)

PDF排版（print）阶段的参数解析/序列化纯函数。

⚠️ 默认值（``DEFAULT_PARAMS``）与下拉候选表的**唯一事实来源**已上移到
``panels/params_spec.py``（各阶段共用一张表，避免同一参数在「控件初值 /
``_apply_args`` 兜底 / ``reset_to_default``」三处各写一遍而漂移）。本模块只保留
print 专用的解析/序列化纯函数，并把 ``DEFAULT_PARAMS`` 重新导出以兼容既有导入。

表单 UI 见 print_form.py，面板状态见 print_panel.py。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `parse_color(text: str) -> QColor` | 解析 'r,g,b'（0~255）颜色字符串，非法时抛出 ValueError。 |
| `parse_margin4(text: str)` | 解析边距简写：1/2/3/4 值（CSS 简写）→ [上,右,下,左]；空→None。 |
| `margin_to_text(value) -> str` | 边距列表 → 表单文本：**恒写成四个值**（上,右,下,左）。 |

#### `parse_margin4(text: str)`

解析边距简写：1/2/3/4 值（CSS 简写）→ [上,右,下,左]；空→None。

⚠️ 必须与 ``utils.margin_utils.normalize_margin`` 同口径
（2026-09-26 审计 #13）：三值「上,左右,下」是合法写法（spec 的
title_margins 报错文案也明说 1/2/3/4），原先这里拒绝三值、同样的值
走参数容器却能跑——表单比校验器更严，没有道理。

⚠️ **允许负值**（用户 2026-11-21：「设 0 还不合适，可以继续往负值设」）：
负边距 = 图片顶出纸边、超出部分被裁掉。区间与校验器同一份常量
（``core.command_spec.PRINT_MARGIN_MIN_MM/LIMIT_MM``）——界面若比校验
更宽，用户填了 -300 要等点「生成PDF」才被拒，是更难查的那种错。

#### `margin_to_text(value) -> str`

边距列表 → 表单文本：**恒写成四个值**（上,右,下,左）。

用户 2026-11-02：通用边距显示成 ``20,20,20,20``（不再压成 ``20``），
四边一目了然；``parse_margin4`` 收得下同样写法，往返不变形。

---

## `desktop.components.panels.print_sections`

源码：[`desktop/components/panels/print_sections.py`](../../desktop/components/panels/print_sections.py)

print 表单的五个分区（输出与纸张 / 页边距 / 标题 / 页码 / 过滤）。

从 ``print_form.PrintFormMixin`` 拆出。每个 ``_build_xxx_section`` 只负责
"往 root 里加一节的控件并把控件挂到 self 上"，**取值与回填不在这里**
（见 print_panel）。

* 依赖（均来自 ``PrintFormMixin`` / ``PrintPanel``）：
  ``_section`` ``_add_row`` ``_line_edit`` ``_make_combo`` ``_spin_with_unit``
  ``_color_row`` ``_add_node_row`` ``_clear_node_rows`` ``_sync_enabled``
* 被依赖：``PrintFormMixin.build_form`` 依次调用本模块的五个 builder

⚠️ 控件在**本模块**创建、却在 ``PrintPanel`` 里读写（``get_args`` /
``_apply_args`` / ``_connect_preview_signals``）——这条跨模块的隐式契约由
``tests/selftests/printing/print_form_split.py`` 钉住：新增分区必须同时登记它挂到
self 上的控件名，否则漏挂没人会发现。

### `class PrintSectionsMixin(PrintInsetMixin)`

print 面板的分区构建（由 PrintFormMixin 继承）。

继承 ``PrintInsetMixin`` 是因为标题节/页码节都要调 ``_make_inset`` /
``_add_inset_rows``；MRO 上它排在 ``PrintFormMixin`` 之后，通用工具
（``_section`` 等）由最终类 ``PrintPanel`` 的线性化解析到，无需再继承。

---

## `desktop.components.panels.print_text_layout`

源码：[`desktop/components/panels/print_text_layout.py`](../../desktop/components/panels/print_text_layout.py)

「位置 / 文字方向」的固定取值：桌面端不给选，但历史参数要原样回显。

从 ``print_form.PrintFormMixin`` 拆出。这一段**不碰任何控件**，只回答
"这段文字的位置 / 方向该导出成什么"，是全类里依赖最少的一块：

* 依赖：`self._fixed_layout_echo`（由 ``PrintPanel.__init__`` 初始化）
* 被依赖：``PrintFormMixin``（从而 ``PrintPanel``）；``print_panel.get_args``
  经 ``_fixed_layout`` 取值，但不 import 本模块

拆出来的理由：它是**纯取值规则**（界面删了控件、参数键还在），和控件构建
没有任何共同点；留在表单 Mixin 里只会让人以为"改界面会改到它"。

### `class PrintTextLayoutMixin`

print 面板「位置」「文字方向」的固定取值（由 PrintFormMixin 继承）。

---

## `desktop.components.panels.rembg_panel`

源码：[`desktop/components/panels/rembg_panel.py`](../../desktop/components/panels/rembg_panel.py)

图片去底色（rembg）阶段面板：只有去底色自己的参数。

⚠️ 2026-10-22 用户口径：**去底色直接整个图片去底色**——这里没有 ``border``，
项目里也已没有 ``area``。按检测框裁图挪到了第二步「检测版框」的
「提交本次任务」（参数与落地都在那边，见 ``detect_panel`` 与
``stages/detect_stage.run_detect_submit_stage``）。

由此一并删掉的还有 ``whole_page_only``：那套锁是给旧模型用的，
现在去底色压根不看框。

### 模块常量

| 名称 | 值 |
| --- | --- |
| SEAL_AREA_SLIDER_MAX | `2000` |
| BLUR_SLIDER_MAX | `10` |
| FEATHER_SLIDER_MAX | `10` |
| BLUR_DEFAULT_VALUE | `2` |
| FEATHER_DEFAULT_VALUE | `2` |
| SAMPLE_MAX | `4` |
| SAMPLE_DEFAULT_VALUE | `2` |
| SAMPLE_CHECK_TIP | `"整页先按 N 倍插值放大再做阈值判定、最后缩回原尺寸（超采样）：边缘细节保留更多、锯齿更少（1bit 输出存盘会重…"` |
| SAMPLE_LOCKED_TIP | `"上游「提取图片」的倍数 ≥2，图片已经放大过（提取时等于隐式指定了取样倍率 1）：取样倍率自动为 1，不可再设置"` |
| PREPROCESS_CHECK_WIDTH | `92` |

### `class RembgPanel(StagePanel)`

图片去底色阶段面板：可选预处理 / 算法 / 局部窗口 / type / offset / 印章参数。

高级去底色打开后，面板顶部多「预处理（可选）」（默认展开）：可勾选
去噪模糊，只作用于阈值判定用的灰度图；不勾选时参数为 0，后端跳过。
还有「取样倍数」（用户 2026-12-01）：勾选后整页按 N 倍（下拉 1/2/3/4
四档，勾选默认 2）插值放大判定、出口缩回原尺寸（超采样抗锯齿），
未勾选 = 1（不取样）。
（这里**没有锐化**：产物是二值/原灰度上色，锐化只挪掩码边界，只会让笔画
变粗并把污渍/纸纹放大，见 ``utils/image_utils.preprocess_gray``。）
底部多「后处理（可选）」（默认展开）：高斯羽化在二值/灰度/彩色结果之上
整体再处理一遍，输出处理后的结果。

整图阈值去底（11 种算法可选，每种带一套推荐窗口/灵敏度）；参数经 get_args
收集后传给子进程。阶段默认值取 ``params_spec.DEFAULTS["rembg"]``；算法变化时
**窗口/灵敏度**跟着换——优先用「该算法自己调过的值」（:mod:`rembg_params_memory`
跨会话记在 ``ui.json``），没有才用推荐值（见 :meth:`_apply_recommended_params`）。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `set_sample_locked(locked: bool) -> None` | 锁定/解锁取样倍率（用户 2026-12-01 口径）。 |
| `get_args() -> dict` | 收集去底色参数（预处理/算法/窗口/k/type/offset/印章/后处理）。 |

##### `set_sample_locked(locked: bool) -> None`

锁定/解锁取样倍率（用户 2026-12-01 口径）。

**取样倍率是相对原图说的**：上游「提取图片」zoom >= 2 时图已经放大过，
等于提取时隐式指定了取样倍率 1——此时勾选框与倍数下拉都禁用，
:meth:`get_args` 恒输出 1，用户不可再设置；解锁恢复自由控制。
状态变化补发 ``param_edited``：预览/暂存按新口径立即重算。

⚠️ 这是面板的**参数化入口**（同 ``ImpositionPanel(enable_switch=…)`` 的
范式）：面板不感知"任务流程"，锁定与否由宿主页面按 store 判定后传入。

---

## `desktop.components.panels.rembg_params_memory`

源码：[`desktop/components/panels/rembg_params_memory.py`](../../desktop/components/panels/rembg_params_memory.py)

去底色：**每种算法上次手调过的窗口/灵敏度**的记忆（跨会话）。

用户 2026-11-24 口径：切算法要跟着切最优值，但**自己改过的值要记下来**——切走
再切回来应该还是自己那组，而不是又跳回推荐值。

落点：数据根 ``ui.json`` 里的一节 ``rembg_algorithm_params``::

    {"last_task": "0012",
     "rembg_algorithm_params": {"niblack": {"window": 45, "k": 0.35}}}

为什么放 ``ui.json``：它已经是「跨任务的界面小状态」的落点（见
``desktop/store/ui_state.py`` 的模块说明：任务级在 ``tasks/<id>/ui.json``，
跨任务的在数据根 ``ui.json``）。再开一个文件只会让界面状态散成两处。

为什么不走 store：面板没有 store —— ``StagePanel`` 的契约只有
``get_args / apply_args / reset_to_default``（见 ``AGENTS.md``「公共组件只认
输入目录 + 输出目录」）。这里只用「读—改—写 JSON」+ 数据根，不碰任何任务数据。

⚠️ 写盘是「读—改—写」，**只改自己那一节**：``last_task`` 等其它键必须原样保留。
⚠️ 所有函数**失败都不抛**（记忆丢了只是回到推荐值，绝不能让界面操作失败）。

### 模块常量

| 名称 | 值 |
| --- | --- |
| SECTION_KEY | `"rembg_algorithm_params"` |
| WINDOW_MIN | `3` |
| WINDOW_MAX | `201` |
| K_MIN | `0.0` |
| K_MAX | `1.0` |

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `ui_path() -> Path` | 记忆的落点：数据根下的 ``ui.json``。 |
| `load() -> dict[str, dict]` | 读回记忆：``{算法 key: {"window": int, "k": float}}``（失败返回空字典）。 |
| `remember(algorithm: str, params: Optional[dict]) -> bool` | 记下某算法的手调值；``params=None`` ⇒ 抹掉该条目（回到"用推荐值"）。 |
| `clear_all() -> bool` | 清空全部记忆（设置页/自测用）；不碰 ``ui.json`` 的其它键。 |

#### `ui_path() -> Path`

记忆的落点：数据根下的 ``ui.json``。

⚠️ 每次调用都重新取数据根（用户可以在设置页改目录），不做缓存；自测用它
把文件指到临时目录（patch 这个函数即可，**不要**调 ``set_guji_data_dir``，
那会改用户的位置指针）。

#### `remember(algorithm: str, params: Optional[dict]) -> bool`

记下某算法的手调值；``params=None`` ⇒ 抹掉该条目（回到"用推荐值"）。

返回是否写盘成功。值非法（窗口/灵敏度越界）或算法未登记时按 ``None``
处理，免得把脏值记成"用户的最优"。

---

## `desktop.components.preview_windows`

源码：[`desktop/components/preview_windows.py`](../../desktop/components/preview_windows.py)

子任务**非模态预览窗**的开关集合（创建任务页与任务流程页共用）。

## 为什么抽出来

两个页面各有一份一模一样的四十行：开窗 / 已开就前置 / 关窗后从字典摘掉 /
离开页面全部关掉。复制粘贴的代价不是行数，而是**规则会分叉**——例如
"同一任务不重复开""关掉的窗口不要留在字典里""离开页面别让窗飘着"，改一边
忘一边就会变成两个页面行为不一致（历史 bug：创建页关了窗，流程页还留着）。

## 边界（为什么工厂是参数不是 import）

本组件**不 import 任何页面**：打开什么窗口由宿主给 ``factory``（
``Callable[[任务号], QWidget]``）。这样 ``components`` 不会反向依赖
``pages``，创建页与流程页共用同一份实现，将来 BPM 里别的页面也能直接用。

### `class PreviewWindowManager`

按任务号管理一批非模态预览窗。

:param factory: ``task_id -> 窗口对象``。窗口需支持 ``show`` / ``isVisible``
    / ``raise_`` / ``activateWindow`` / ``close``（``QWidget`` 子类即可）。
    ⚠️ 窗口必须 ``WA_DeleteOnClose``（项目里的 ``TaskPreviewDialog`` 已是），
    本类靠 ``destroyed`` 信号把它从字典里摘掉。
:param parent_widget: 交给 ``destroyed`` 槽做"宿主还活着吗"的判据。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(factory: Callable[[str], Any], parent_widget: Any=None)` | — |
| `windows() -> dict[str, Any]` | 当前开着（或已创建）的窗口快照（``{任务号: 窗口}``）。 |
| `get(task_id: str)` | — |
| `open(task_id: str)` | 开（或前置）窗口；任务号为空返回 ``None``。 |
| `close_all() -> None` | 关掉全部窗口（离开宿主页面 / 重置表单时用）。 |

##### `open(task_id: str)`

开（或前置）窗口；任务号为空返回 ``None``。

- 已经开着 ⇒ ``raise_`` + ``activateWindow``，**不**叠第二个窗口；
- 底层对象已被销毁（关窗后 ``WA_DeleteOnClose``）⇒ 当没有，重开一个。

---

## `desktop.components.print_insert_dialog`

源码：[`desktop/components/print_insert_dialog.py`](../../desktop/components/print_insert_dialog.py)

第四步「插入图片」弹窗面板：**上传图片 / 恢复已删除图片**。

用户 2026-10-31 的口径：

- 缩略图右键给「删除当前图片 / 向前插入图片 / 向后插入图片」；
- 「插入图片」按钮从缩略图**顶部**挪到缩略图**下面**，点开是弹窗；
- 弹窗两个页签：「上传图片」拖入/选择本地图、「恢复图片」列出已删除的图
  （可多选恢复）；
- 底部选落点：**插入第 x 页之前 / 之后**（x = 当前选中的页）。

用户 2026-11-01 的口径（本版）：页签顺序改为「上传图片」在前、「删除恢复」
在后；上传页空白处做成**虚线拖放框**（可拖入图片、点击打开文件选择框）；
恢复页的列表改成**一行多张**的图标网格。

⚠️ 本面板只负责收集用户意图，不碰数据层：恢复/复制由宿主
（``pages/taskdetail/print_list.py``）落盘与执行。

### `class PrintInsertPanel(QWidget)`

「插入图片」弹窗的内容面板。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(*, deleted: list[dict] \| None=None, current_row: int=-1, total: int=0, default_position: str='after', thumb_for: Callable[[str], object] \| None=None, parent=None)` | deleted: print.json 的 deleted_pages 记录；current_row/total 决定页号。 |
| `result_data() -> dict` | 弹窗关闭后宿主读取的三件事：落点 / 恢复哪些 / 新上传哪些。 |

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `image_paths(mime) -> list[str]` | 拖放数据里的**本地图片文件**（扩展名与文件框过滤同源）。 |

---

## `desktop.components.print_manage_dialog.constants`

源码：[`desktop/components/print_manage_dialog/constants.py`](../../desktop/components/print_manage_dialog/constants.py)

「管理图片」弹窗的共享常量（见 :mod:`desktop.components.print_manage_dialog`）。

### 模块常量

| 名称 | 值 |
| --- | --- |
| PENDING_KEY | `"_pending"` |
| TARGET_KEY | `"_target"` |
| CLOSE_SIZE | `18` |
| CHECK_SIZE | `18` |

---

## `desktop.components.print_manage_dialog.helpers`

源码：[`desktop/components/print_manage_dialog/helpers.py`](../../desktop/components/print_manage_dialog/helpers.py)

「管理图片」弹窗的纯几何/缩略图辅助（无 Qt 控件状态）。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `page_label(row: int) -> str` | 条目名称 = **页码**（列表当前位置，写法与图片拼版一致）。 |

#### `page_label(row: int) -> str`

条目名称 = **页码**（列表当前位置，写法与图片拼版一致）。

用户 2026-11-02：不再用四位补零的文件名（拖动/删除后它跟 PDF 页序对不上）；
2026-11-29 起页码统一成阿拉伯数字「第1页」（``services.imposition.page_label``
是唯一来源，这里只是借来用——⚠️ 别再调回本函数自身，那会无限递归）。

---

## `desktop.components.print_manage_dialog.panel`

源码：[`desktop/components/print_manage_dialog/panel.py`](../../desktop/components/print_manage_dialog/panel.py)

「管理图片」内容面板（草稿）：:class:`PrintManagePanel`。

### `class PrintManagePanel(QWidget)`

「管理图片」内容面板（草稿）。

``entries`` 是宿主传入的**当前**待打印条目（会被逐条复制，面板改动不影响
入参）；``deleted`` 是 ``print.json`` 的 ``deleted_pages``，供面板内的
「插入图片 → 删除恢复」页签使用。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(*, entries: list[dict] \| None=None, deleted: list[dict] \| None=None, thumb_for: Callable[[str], object] \| None=None, parent=None)` | entries: [{file, label, rect?}]；deleted: print.json 的已删除记录。 |
| `refresh_thumb(file_text: str) -> None` | 后台缩略图就绪：按**文件路径**找回那一格，就地换图标。 |
| `refresh_thumbs() -> None` | 整批刷新（所有小图都生成完时调用；此时只读缓存，开销很小）。 |
| `entries() -> list[dict]` | 当前草稿顺序（宿主在「保存」后读取；含 ``_pending`` 标记）。 |

##### `refresh_thumb(file_text: str) -> None`

后台缩略图就绪：按**文件路径**找回那一格，就地换图标。

弹窗打开时缩略图可能还没渲完（首次进入本步），生成一张就补一张；
按路径而不是行号，用户此时拖动/删除过也不会刷错格。

---

## `desktop.components.progress_row`

源码：[`desktop/components/progress_row.py`](../../desktop/components/progress_row.py)

执行进度：细进度条 + 计数文案（**独立功能页共用的那一条**）。

为什么要有这个组件（2026-10-03）：

- 任务流程页早就有进度条（``desktop/pages/taskdetail/view.py`` 的
  ``stage_progress``），但**独立功能页一条都没有**——点「开始提取 / 去底色 /
  生成 PDF」之后，右栏只有一行"正在处理…"的文字，几十秒的活儿看不出跑到
  哪儿了；
- 数字必须和条**放在一起**：页头状态行与右栏底部隔着一屏，对不上号；所以
  计数（``12/48　25%``）直接跟在条右边，同一行读完。

四个状态方法（:meth:`start` / :meth:`update` / :meth:`succeed` / :meth:`fail`）
**谁在执行不重要**——``StepControl``（四个步骤页）与拼版页都用它，视觉与
口径只有一份。

⚠️ **总量未知**是常态而不是例外（print 的合成阶段、拼版合成、detect 出框
之前都报不出 total），此时 :class:`~desktop.ui.widgets.ProgressLine` 走
"来回滑动"的未知态，计数文案相应地不写 ``x/y``。

### `class ProgressRow(QWidget)`

一行执行进度：左侧细进度条（伸展）+ 右侧计数/状态文案。

对外只认上面那四个状态方法加 :meth:`reset`。**不要**直接去摸
``self.bar.setRange/setValue``——计数文案、颜色、未知态滑块都得跟着一起
变，绕过方法就会漏掉其中一样。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(parent=None, noun: str='')` | ``noun`` 是这一步的计量单位（"页"/"张"），只影响完成文案。 |
| `start(text: str='正在处理…') -> None` | 开始执行：条先摆出来（未知态滑块），计数位置显示提示文案。 |
| `update(done: int, total: int) -> None` | 一次进度汇报：有 total 就定量显示 ``done/total  百分比``。 |
| `succeed(text: str='') -> None` | 成功：条走到头，文案写最终计数（不给文案就只写"完成"）。 |
| `fail(text: str='执行失败') -> None` | 失败：条**停住**（不清零——停在出错那一刻才看得出跑到哪儿），文案转红。 |
| `reset() -> None` | 收工复位：条与文案都藏起来（下次 :meth:`start` 再点亮）。 |
| `unit() -> str` | 计量单位后缀（"页"/"张"；没给单位就是空串）。**公开**访问器。 |
| `done_text() -> str` | 按"最后一次已知上限"拼收尾文案（``完成 12/12 页``）。 |

##### `start(text: str='正在处理…') -> None`

开始执行：条先摆出来（未知态滑块），计数位置显示提示文案。

⚠️ **先显示、后知总量**：多数命令第一步是"数一遍文件"，那之前 total
拿不到；此时若把控件藏起来，用户会以为点了没反应。

##### `done_text() -> str`

按"最后一次已知上限"拼收尾文案（``完成 12/12 页``）。

给宿主（``StepControl``）在成功时用：有些命令最后一页不补发 progress
（print 只在 %10 与末页发，rembg 的失败张不计入 done），靠"最近一次
进度"会停在 90%。总量未知时只说"已完成"——别写"完成 0 页"。

---

## `desktop.components.step_bar.bar`

源码：[`desktop/components/step_bar/bar.py`](../../desktop/components/step_bar/bar.py)

横向步骤条 :class:`StepBar`（真实步骤 + 条件「图片拼版」可选节点）。

### `class StepBar(_StepBarPaintMixin, QWidget)`

横向步骤条：真实步骤按顺序排列，当前步骤高亮、已完成步骤打勾。

除真实步骤外还支持一个**条件虚线节点**（「图片拼版」可选节点）：
默认隐藏，``set_imposition_visible(True)`` 时插在**指定位置**——位置由
构造参数 ``optional_after`` 决定（默认流程 = 插在倒数两个步骤之间）。
伪步骤下标 ``imposition_index`` 是**步骤条上的格序**（含可选节点占位），
``set_current`` / ``current_changed`` 都以它表达"当前在看拼版详情"。

⚠️ **BPM 驱动**（``docs/tasks/bpm.md`` 的 M2）：真实步骤的顺序与可选
节点的位置都来自本任务流程的槽位表（宿主
``TaskDetailPage._bar_step_titles`` / ``_optional_after_index`` 传入），
换流程只换参数——本组件不认 ``STAGES``、也不数下标猜位置。

节点有两组互相独立的状态线（别合并）：
- **选择态**（``set_imposition_selected``）：节点自己的外观——副标题
  「已选择/未选择」**加上徽标**（处理过 → 绿勾；没处理过 → 灰色「＋」）。
  判据是"这一格自己有没有拼版页"，按节点算（同一步骤可有多个拼版节点）。
- **流向**（``set_imposition_active``）：这条支路是否真的承载流程，判据
  是「在流程中启用图片拼版」开关（＝第四步从哪取图）。生效 → 两侧连接线
  常规点亮；未生效 → 两侧连接线灰色虚线，同时「去底色 → PDF排版」画一条
  从节点上方绕过的绕行线（``_draw_imposition_bypass``）——关掉开关时
  第四步取的是上一步产物，线不能说谎。
⚠️ 2026-10-23 用户报障前这两条是拧在一起的（徽标跟流向走、流向跟"有没有
拼版页"走），于是"有拼版页但没启用"时流程仍然经过拼版。分成两条后：
有页+未启用 = 绿勾 + 绕行线。

节点的宽度与间距分成两件事（都踩过坑，别再合并）：
- **槽位**与真实步骤等宽（``imposition_slot`` + stretch 1）→ 步骤间距均分；
- **节点框**只在槽位里靠左、宽度不超过内容但有统一默认下限
  （``QSizePolicy.Maximum`` + ``_NODE_MIN_W``）→ 不被拉宽、宽窄一致。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(steps, parent=None, optional_after=None, unmapped=None, bar_indices=None, optional_bar_index=None, optionals=None)` | 按给定步骤标题逐项构建；steps 允许传生成器。 |
| `set_current(index: int) -> None` | 设置当前步骤的**格序**并同步各步骤高亮与徽标。 |
| `mark_completed(index: int) -> None` | 标记某步骤已完成（徽标改为对勾，连接线着色）。 |
| `set_steps(texts) -> None` | 兼容旧调用：只更新标题文本。 |
| `set_imposition_visible(visible: bool) -> None` | 显示/隐藏**全部**可选（虚线）节点（随流程图里有没有这一格）。 |
| `set_imposition_selected(selected: bool) -> None` | 把**全部**可选节点设成同一个选择态（兼容面：单节点流程/自测用）。 |
| `set_imposition_node_state(bar_index: int, *, selected: bool \| None=None, active: bool \| None=None) -> None` | 按**格序**设**某一个**可选节点的选择态/流向（B 方案）。 |
| `set_imposition_node_progress(bar_index: int, progress: tuple[int, int] \| None) -> None` | 按**格序**设某个可选节点的**后台合成进度**（``None`` = 没在合成）。 |
| `set_imposition_active(active: bool) -> None` | 把**全部**可选节点设成同一个生效态（兼容面：单节点流程/自测用）。 |
| `set_step_status(index: int, status: str, progress: tuple \| None=None, completed: bool \| None=None) -> None` | 设置某步骤状态；progress 为 (已完成, 总数) 时拼出 "成功 · 84/84"。 |
| `reset_statuses() -> None` | 全部步骤恢复为未执行，并清空已完成标记。 |

##### `__init__(steps, parent=None, optional_after=None, unmapped=None, bar_indices=None, optional_bar_index=None, optionals=None)`

按给定步骤标题逐项构建；steps 允许传生成器。

``optional_after`` 是**可选节点（拼版）插在第几个真实步骤之后**
（``None`` = 插在最后一步之前，沿用旧行为；``-1`` = 插在**最前**，
拼版排在所有真实步骤之前——流程图这么画时宿主要能如实渲染，
任务 #0027 踩坑）。⚠️ 这是 BPM 驱动的
关键参数（``docs/tasks/bpm.md`` 的 M2）：默认流程下它等于
``len(steps) - 1``（拼版在「图片去底色」与「PDF排版」之间，与旧
硬编码一致）；自定义流程把拼版排到别处时，宿主按槽位表的
``bar_index`` 算出来传进来，**连线/绕行线也跟着挪**。

⚠️ **``optionals``：可选节点的完整清单**（B 方案，2026-10-17）：
``[(插在第几个真实步骤之后, 格序, 标题), …]``。同一步骤可以画多个
可选节点（两个「图片拼版」），只传一个的话第二个在流程条上**凭空
消失**——用户看到的就是"任务详情没有完整显示自定义流程"。
不给 ``optionals`` 时按 ``optional_after`` / ``optional_bar_index``
推导出**一个**（既有调用方与全部现存流程一字不改）；清单为空也照样
建一个隐藏占位（``imposition_node`` 等属性必须始终存在）。

⚠️⚠️ **下标只有一种语义 = 步骤条格序 ``bar_index``**（``docs/tasks/bpm.md``
「三套下标」里的第①种，**含可选节点自己占的格子**）。``bar_indices``
是"第几个真实步骤 ↔ 它的 ``bar_index``"的映射表，由宿主按本任务槽位表
给（``view.py::_build_step_bar``）；``optional_bar_index`` 是拼版节点
自己的格序。

此前 :class:`StepItem` 拿的是**真实步骤的序数**（``enumerate(steps)``），
与格序只差"可选节点之前"那一段——默认流程里 ``print`` 序数 3 / 格序 4，
于是：点「PDF排版」发出去的是 3，宿主按格序查表得到**图片拼版**（点一个
步骤打开另一个步骤）；``set_step_status(4)`` 撞上 ``0 <= 4 < 4`` 被
**静默 return**，PDF排版的状态/进度/打勾从来不上屏（用户 2026-10-06
报"bug 非常多"）。现在寻址一律走格序，徽标数字仍按**真实步骤序**显示
（那是给人看的"第几步"，与寻址无关，见 :meth:`_sync`）。

##### `mark_completed(index: int) -> None`

标记某步骤已完成（徽标改为对勾，连接线着色）。

``index`` 是**格序**（与 :meth:`set_step_status` 同一口径）。

##### `set_imposition_visible(visible: bool) -> None`

显示/隐藏**全部**可选（虚线）节点（随流程图里有没有这一格）。

⚠️ 槽位要一起隐藏：只藏节点的话，那格等宽槽位还占着位置，流程条上会
留出一段空白（第四步/PDF 看起来被推远）。
另外节点显示时行顶边距 6→18：给绕行线留一条**走线带**——拼版未生效
时「去底色 → PDF排版」的线要贴着节点上方绕过去（见
``_draw_imposition_bypass``），不预留高度弧线会顶到卡片边框。

##### `set_imposition_selected(selected: bool) -> None`

把**全部**可选节点设成同一个选择态（兼容面：单节点流程/自测用）。

⚠️ 选择态其实是**按节点**的（B 方案：同一步骤多个「图片拼版」各选各的，
见 :meth:`set_imposition_node_state`）。这个方法只负责"一刀切"——
现在只有"单节点流程"与自测会走到它，宿主的多节点刷新走按节点那一个。

##### `set_imposition_node_state(bar_index: int, *, selected: bool | None=None, active: bool | None=None) -> None`

按**格序**设**某一个**可选节点的选择态/流向（B 方案）。

- ``selected``：这一格**自己**处理过没有（副标题 + 徽标），按节点算；
- ``active``：这条支路**在不在流程里**（连接线点亮 or 绕行），按流程级
  的启用开关算，所以同一步骤的多个节点通常一样。

⚠️ 同一步骤可以有多个「图片拼版」节点（用户 2026-10-17 的流程图：开头
一个、网关「是」分支里又一个）：操作了(1) 不该让(2) 也变成「已选择」/
绿勾（用户 2026-10-18 报障）。所以宿主要**逐节点**算、逐节点刷；
``set_imposition_selected`` / ``set_imposition_active`` 那种"一刀切"
只在单节点流程里等价。

##### `set_imposition_node_progress(bar_index: int, progress: tuple[int, int] | None) -> None`

按**格序**设某个可选节点的**后台合成进度**（``None`` = 没在合成）。

用 ``(已处理, 总数)`` 让这一格显示「执行中 · 37/105」+ 主色实心圆，
与「图片去底色」那种真实步骤在流程条上的表达同一套（用户 2026-12-12）。

⚠️ 与 :meth:`set_imposition_node_state` **刻意分开**：那个每次文档刷新
   都会调一遍（只改"选择态/流向"），若它顺手把进度抹掉，用户每存一次
   版面、流程条上的"执行中"就会闪一下。

##### `set_imposition_active(active: bool) -> None`

把**全部**可选节点设成同一个生效态（兼容面：单节点流程/自测用）。

生效 → 两侧连接线常规点亮；未生效 → 两侧连接线灰色虚线、主流程改走
节点上方的绕行线。与 ``set_imposition_selected``（节点自己的选择外观
+ 徽标）互不取代：选了但还没启用时，节点显示「已选择」+ 绿勾，但线
仍然是灰色虚线 + 绕行。

⚠️ **一刀切**：多节点流程里宿主走 :meth:`set_imposition_node_state`。

##### `set_step_status(index: int, status: str, progress: tuple | None=None, completed: bool | None=None) -> None`

设置某步骤状态；progress 为 (已完成, 总数) 时拼出 "成功 · 84/84"。

``index`` 是**格序 ``bar_index``**（与 :meth:`mark_completed`、
:meth:`set_current`、``current_changed`` 同一口径）。⚠️ 早先这里拿它
当 ``self.buttons`` 的**位置**下标，于是可选节点之后的每一步都差一段
——默认流程里「PDF排版」格序 4 而 ``len(buttons) == 4``，撞上
``0 <= 4 < 4`` 被**静默 return**，它的状态/进度/打勾从来不上屏。

completed=False 但 status='success' 不可能出现；completed=True 而
status 为失败/中断时，徽标保持对勾、副标题仍显示最近一次的结果。

---

## `desktop.components.step_bar.constants`

源码：[`desktop/components/step_bar/constants.py`](../../desktop/components/step_bar/constants.py)

步骤条的共享常量与状态配色（见 :mod:`desktop.components.step_bar`）。

### 模块常量

| 名称 | 值 |
| --- | --- |
| UNMAPPED_DETAIL | `"未接入"` |
| _BADGE | `26` |
| _CONNECTOR_W | `38` |
| _BYPASS_CLEAR | `28` |
| _NODE_MIN_W | `140` |

---

## `desktop.components.step_bar.widgets`

源码：[`desktop/components/step_bar/widgets.py`](../../desktop/components/step_bar/widgets.py)

步骤条的节点控件：徽标 / 占位连接件 / 可省略标签 / 真实节点 / 可选节点。

### `class StepItem(QFrame)`

单个步骤：徽标 + 标题 + 状态副标题，整块可点击。

外层只负责在步骤条里占位（等宽拉伸，保证徽标横向均匀），
真正的底色/悬停胶囊是内层 ``#stepPill``——它贴合内容宽度，
避免当前步骤的高亮底色被拉成一整格的"按钮"。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(index: int, title: str, parent=None)` | 初始化单个步骤项：徽标 + 标题 + 副标题，整块可点击。 |
| `set_title(title: str) -> None` | 只替换标题文案，不改动状态与徽标。 |
| `set_status(status: str, detail: str='', badge_status: str='') -> None` | status 决定副标题/标题色，badge_status 决定徽标（缺省同 status）。 |
| `set_current(current: bool) -> None` | 设置是否为当前步骤，切换高亮底色与标题字重。 |
| `set_unmapped(flag: bool=True) -> None` | 标记为「图上有、但还没有对应功能」的**灰节点**（2026-10-05）。 |
| `paintEvent(_event) -> None` | 自己画胶囊：样式表一旦出现在子树里，Qt 会把 QFrame 底色填白 |
| `enterEvent(event) -> None` | Qt 事件覆写：鼠标移入时进入高亮态。 |
| `leaveEvent(event) -> None` | Qt 事件覆写：鼠标移出时恢复常态。 |
| `mouseReleaseEvent(event) -> None` | Qt 事件覆写：松开（提交本次编辑）。 |

##### `__init__(index: int, title: str, parent=None)`

初始化单个步骤项：徽标 + 标题 + 副标题，整块可点击。

index 为步骤下标（从 0）；pill 为真身胶囊，底色由 paintEvent 自绘
（不用样式表），current 高亮由 _apply_style 控制。

##### `set_status(status: str, detail: str='', badge_status: str='') -> None`

status 决定副标题/标题色，badge_status 决定徽标（缺省同 status）。

两者分开是为了表达"这一步有产出，但最近一次重试失败"：
徽标仍是对勾，副标题用失败色写明最近一次的结果。

##### `set_unmapped(flag: bool=True) -> None`

标记为「图上有、但还没有对应功能」的**灰节点**（2026-10-05）。

用户在流程图上可以画任意节点（bpmn.io 里加一个「OCR 识别」之类），
本程序没有对应实现。这类节点**不再被静默丢掉**（界面上根本找不到
"流程节点对不上"），而是照常占一格、显示为灰色并标注「未接入」。

**仍可点**：点了由页面解释怎么接上（改名成已有步骤名）或怎么删掉
——比"点了没反应"或"直接不显示"都好解释。

##### `paintEvent(_event) -> None`

自己画胶囊：样式表一旦出现在子树里，Qt 会把 QFrame 底色填白
（盖住步骤条的卡片底色），所以这里不用样式表。

胶囊**始终**有 SURFACE 实底 + 实线 border：实底用来遮住从框后面
穿过的连接线（见 ``StepBar._draw_connectors``），实线 border 是
真实步骤的视觉语言（可选节点才是虚线）。高亮底色（当前/悬停）
叠在实底之上。

---

## `desktop.components.task_table`

源码：[`desktop/components/task_table.py`](../../desktop/components/task_table.py)

任务列表表格组件：每行带阶段状态胶囊与 详情/删除 操作按钮。
「任务节点」原来是一整串 ``提取图片:成功  检测版框:成功 …`` 纯文本，
列宽一紧就被截断、颜色上也没法区分成败。现在改为状态胶囊，颜色来自统一的
语义色，鼠标悬停能看到完整阶段名与进度。

⚠️ **每行的胶囊数量不固定**（用户 2026-10-03："节点到底有几个需要根据详情
决定"）：详情里启用了「图片拼版」的任务会多一个「拼版」胶囊，插在「PDF」前面；
没启用的仍是四个。哪些胶囊由 ``desktop/workers/task_rows_worker.py`` 按任务
逐个判定，本组件只负责把给定的 stages 画出来——**别在这里写死数量**。

### 模块常量

| 名称 | 值 |
| --- | --- |
| ROW_HEIGHT | `56` |

### `class NameLabel(QLabel)`

任务名标签：按可用宽度自动省略中间部分。

``QTableWidgetItem`` 会自己省略，换成 QLabel 后得自己来——否则长名字
把拉伸列越撑越宽、表格被挤出横向滚动条。
⚠️ 省略时机放在 ``resizeEvent`` 而不是建表时：那时表格还没布局、
``columnWidth()`` 只有几十像素，会把名字截成空串（已踩，表现为「名称列空白」）。
宽度不足 ``_MIN_ELIDE_WIDTH`` 时一律显示全名，等真实宽度来了再收。

下划线改为 ``paintEvent`` 自绘：字体原生下划线紧贴字形底部，间距不可调；
自绘后用 ``_UNDERLINE_GAP`` 控制【基线】到下划线的留白，线宽 1px，颜色跟随
``linkColor``（hover 切换时同步更新）。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(text: str, parent=None)` | 记下完整名字，先按全名显示，等布局给出真实宽度再省略。 |
| `setLinkColor(color: QColor) -> None` | 同步文字颜色与下划线颜色。 |
| `linkColor() -> QColor` | — |
| `full_text() -> str` | 完整任务名（省略后的 ``text()`` 可能带 …）。 |
| `resizeEvent(event)` | 宽度变化时重算省略；宽度还没定（未布局）就保持全名。 |
| `paintEvent(event)` | 先让父类画文字，再在文字下方自绘一条同色下划线。 |

##### `setLinkColor(color: QColor) -> None`

同步文字颜色与下划线颜色。

不再依赖 stylesheet 里的 ``color:``（paintEvent 解析不了），
统一走这个方法——hover 进入/离开都调它。

##### `paintEvent(event)`

先让父类画文字，再在文字下方自绘一条同色下划线。
✅ 使用字体基线计算位置，不再依赖boundingRect，gap修改生效。
下划线只覆盖**实际文字宽度**（不铺满整个 label），和网页 <a> 行为一致；

### `class StageChips(QWidget)`

一行若干个阶段状态胶囊（数量由调用方给的 stages 决定，常见 4~5 个）。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(stages: list[dict], parent=None)` | 按 stages 逐项生成状态胶囊；每项需含 short/status/tip。 |

### `class TaskTable(QWidget)`

任务列表表格：每行带阶段状态胶囊与 详情/删除 操作。

列固定为 序号 / 任务名 / 创建时间 / 任务节点 / 操作；源文件路径
不成列，仅作为任务名 tooltip。open_detail / delete_request 信号
分别携带任务 id。

「序号」列 = **任务编号**（``0001``、``0002``…，即 ``task["id"]`` 与
任务目录名），不是行号——排序/搜索/翻页都不改变它。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(parent=None)` | 初始化表格：5 列布局、行高与表头对齐。 |
| `set_data(rows: list[dict]) -> None` | rows: [{id, name, source_path, created_at, stages}] |
| `select_task(task_id: str) -> bool` | 选中并滚动到指定任务所在行，返回是否找到。 |

##### `__init__(parent=None)`

初始化表格：5 列布局、行高与表头对齐。

表头对齐跟随各列内容（序号/时间居中、名称/状态左对齐，均垂直居中）；
任务名称列自适应拉伸（占主要宽度），其余列按 _COLUMN_WIDTHS 固定宽度。

##### `set_data(rows: list[dict]) -> None`

rows: [{id, name, source_path, created_at, stages}]

stages 为 ``[{"short": "提取", "status": "success", "tip": "..."}]``；
source_path 不单独成列，仅作任务名的悬浮提示。

⚠️ 「序号」列显示的是**任务自己的编号**（``task["id"]``，如 ``0001``），
不是行号/页内序号：任务号是任务目录名、也是索引里的主键，与排序、
搜索、分页都无关，用户拿它去 ``tasks/0001`` 就能对上号。
（早先用「页内行号 + 全局偏移」，翻页/搜索后同一条任务的号会变，
用户按号找目录会对不上。）

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `task_row_matches(row: dict, keyword: str) -> bool` | 任务行模糊匹配：任务名或源文件名（不含目录）包含关键词，大小写不敏感。 |

#### `task_row_matches(row: dict, keyword: str) -> bool`

任务行模糊匹配：任务名或源文件名（不含目录）包含关键词，大小写不敏感。

任务管理列表页与聚合任务「选择子任务」弹窗**共用**的过滤判据（单一来源）。
只做**子串**匹配就够了——任务名是用户自己起或 PDF 文件名，长度短、
没有拼写容错的需求；上 difflib 之类的模糊算法反而会让「搜 A 出来 B」
变得不可预期。

---

## `desktop.components.update_banner`

源码：[`desktop/components/update_banner.py`](../../desktop/components/update_banner.py)

主窗口顶部的新版本提示条（用户 2026-11-02）。

需求：启动时检查到新版本后，在窗口**顶部**提示，并且用户能**关掉**这条提示。

它是常驻控件而不是 ``InfoBar`` 那种自动消失的浮层——"有新版本"需要一直看得见，
直到用户自己关闭。关闭只影响本次会话，下次启动仍会按检查结果重新提示。

⚠️ 底色/描边走 ``paintEvent`` 自绘（项目硬规则：界面控件不用样式表）。

### `class UpdateBanner(QFrame)`

顶部提示条：一行文案 + 右侧关闭按钮；无文案时自动隐藏。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(parent=None)` | — |
| `message() -> str` | 当前提示文案（空串 = 没有提示）。 |
| `show_message(text: str) -> None` | 显示一条提示；``text`` 为空则隐藏。 |
| `paintEvent(event) -> None` | 自绘浅色底 + 一条主色分隔线（与正文区灰底区分开）。 |

---

## `desktop.components.viewers.edit_sync`

源码：[`desktop/components/viewers/edit_sync.py`](../../desktop/components/viewers/edit_sync.py)

「编辑生效链」的**查看器级原语**——编辑器覆盖文件后如何让界面跟上。

编辑链的完整口径（2026-10-03/04 定）：``ImageEditorDialog``「完成」→ 覆盖真实
文件 → 宿主收到 ``image_saved`` 信号 → 分两步走：

1. **立即上屏**（本调用内）：把编辑结果直接画到大图与条目图标，不等任何
   后台重解码——否则"改完屏幕还是旧图"，看着就是「编辑不生效」；
2. **后台重渲缩略图**：按新文件重生成缓存缩略图，渲好只刷那一条。

本模块把第 1 步与第 2 步的**收尾动作**收成函数（任务流程
``pages/taskdetail/manifest.py`` 与独立任务页 ``modules/thumb_source.py``
共用同一份，不再各写一份 getattr 探测）。缓存目录与重渲 worker 由各宿主
自管——那是两套**有意不同**的缓存布局（``tasks/<id>/thumbnails/`` 与
``singletask/<key>/`` 禁止借道），本模块不掺和。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `show_edited_image(viewer: Any, path_text: str, image=None) -> None` | 编辑结果**立刻**上屏，不等缩略图重渲、不等重新解码文件。 |
| `apply_single_thumb(viewer: Any, path_text: str, cached: str) -> None` | 重渲好的单条缩略图到位：只换这一条，其余条目不动。 |

#### `show_edited_image(viewer: Any, path_text: str, image=None) -> None`

编辑结果**立刻**上屏，不等缩略图重渲、不等重新解码文件。

``apply_edited_image``（``ImageViewerWidget`` 有）能直接把编辑结果画到
大图与条目图标上；没有它的控件（``RembgPreviewWidget``）退到
``refresh_page`` 按新文件重载——那一趟是异步的，但不会显示旧图。

#### `apply_single_thumb(viewer: Any, path_text: str, cached: str) -> None`

重渲好的单条缩略图到位：只换这一条，其余条目不动。

``set_cached_thumb``（``RembgPreviewWidget``）：合并一条 + 刷该条；
``reload_thumb``（``ImageViewerWidget``）：忘掉旧记忆后重取。两者都没有
的控件安静返回（调用方通常随后有大图兜底）。

---

## `desktop.components.viewers.extract_viewer`

源码：[`desktop/components/viewers/extract_viewer.py`](../../desktop/components/viewers/extract_viewer.py)

提取预览控件：左侧**一份** PDF 页缩略图，右侧按页显示提取结果。

用户 2026-10-09 定稿（替换任务详情页旧的「PDF 预览 | 提取结果」双标签——
两个标签各带一套缩略图条，同一本书在界面上出现两份清单）：

- 左侧**只有一份**缩略图：PDF 的每一页（缓存于 ``thumbnails/source``，
  与导入后台任务共用同一条生产链，见 :class:`PdfViewerWidget.set_pdf`）；
- 切到第 N 页时：``stages/extract/`` 里**已有这一页的产物**（任何支持的图片
  格式，见 :meth:`ExtractPreviewWidget.page_product`）→ 直接显示提取结果；
  **没有** → 后台把这一页**真的提取落盘**（与批量提取同一条渲染实现，
  :func:`utils.pdf_extract.extract_single_page`），完成后上屏提取结果——
  「预览即产物」，不再有"预览渲的和提取存的不是同一张图"的两套口径；
- 批量提取照旧落同一目录：浏览过的页已提好，批量跑只是幂等覆盖（原子写）。

⚠️ **「提没提过」按"这一页有没有产物文件"判，不按"当前格式的文件名在不在"**
（用户 2026-11-21：「已經提取了，並且提取參數沒變的情況下，下次切換到當前
圖片，不必要二次提取」）。此前判据是 ``N.<当前ext>`` 存不存在——用户把
「输出格式」从 jpg 换成 png 再翻页（或面板值与批量那次不一致）时，每一页都
被当成"没提过"再提一遍：任务 0034 实测 ``stages/extract`` 里 384 张 jpg
之外又多出 11 张同页号的 png，白付一遍 JPX 解码，还让下游按文件名收集时
同一页出现两条。参数（zoom/dpi）同理**不参与**"要不要再提"：改参数后想
更新产物请点「提取文档图片」整步重跑（那是显式动作，会整本覆盖），翻页
预览永远复用已有产物、绝不静默重写。

参数（zoom/ext/quick/dpi）由宿主经 :meth:`set_params_provider` 注入——读
「图片提取」面板当前的表单值，只用于**决定新提取落盘的文件名/参数**（与点
「执行本步骤」的批量提取产物一致）。表单填到一半 ``get_args()`` 抛
``ValueError`` 时按默认参数兜底。

编辑链：产物是磁盘上的真实文件，放大弹窗/右键对**已提取**的页给
``edit_path``（右键「编辑图片」覆盖回写）；未提取的页仍是矢量页，只有
「预览图片」。回写后经 :attr:`image_saved` 通知宿主（登记 sizes.json、
重生成页缩略图、同步各查看器）——与旧 ``ImageViewerWidget`` 的信号同形，
宿主侧接线不变。

### `class ExtractPreviewWidget(PdfViewerWidget)`

「图片提取」步骤的预览：PDF 页缩略图 + 按页按需提取的产物大图。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(placeholder: str='暂无源文件', parent=None)` | — |
| `release_buffers() -> None` | 离开本步骤：丢掉大图、页缩略图与 PDF 大图字节缓存。 |
| `restore_buffers() -> None` | 回来：从缩略图缓存目录重读页缩略图，并按当前页重走一次切页。 |
| `set_extract_dir(extract_dir: Path \| None) -> None` | 记录/刷新产物目录；当前页已有产物就**立即**切换显示。 |
| `set_params_provider(provider: Callable[[], dict] \| None) -> None` | 注入提取参数来源（宿主读「图片提取」面板表单）。 |
| `extract_path_for(page: int) -> Path \| None` | 第 page 页（0-based）**将要落盘**的产物路径；没有产物目录时为 None。 |
| `page_product(page: int) -> Path \| None` | 第 page 页（0-based）**已有的**产物文件；没提过返回 None。 |
| `current_display_path() -> Path \| None` | 当前大图显示的是**已提取产物**时返回它的路径；PDF 渲染页没有文件。 |
| `navigate(forward: bool) -> None` | 方向键翻页：委托左侧 PDF 缩略图条（切页即触发按需提取）。 |
| `set_pdf(path, placeholder=None, cache_dir=None) -> None` | 换 PDF：提取态全部作废（在飞的提取结果按代际丢弃）。 |
| `refresh_page(path_text: str) -> None` | 某页产物文件被覆盖（编辑器完成/缩略图重生成）：重载当前页大图。 |

##### `release_buffers() -> None`

离开本步骤：丢掉大图、页缩略图与 PDF 大图字节缓存。

本步骤的左列是**PDF 每一页**的缩略图（一本书就是几百上千条），
离开后这些 QIcon 与 ``_page_cache``（24 条 JPEG 字节）都再没人用。

##### `set_extract_dir(extract_dir: Path | None) -> None`

记录/刷新产物目录；当前页已有产物就**立即**切换显示。

批量提取的轮询（``runner._poll_extract_results``）与每次进本步骤的
``_refresh_preview`` 都走这里：文件一出现，大图马上从"等提取"换成
提取结果。还没有产物的页**不打断**当前显示——提取只由「切页」触发，
刷新不该替用户发起提取。

##### `extract_path_for(page: int) -> Path | None`

第 page 页（0-based）**将要落盘**的产物路径；没有产物目录时为 None。

⚠️ 只用于"准备新提取"的落点（文件名跟面板当前 ext 走）；判断"这一页
提没提过"一律走 :meth:`page_product`——那里跨格式认产物。

##### `page_product(page: int) -> Path | None`

第 page 页（0-based）**已有的**产物文件；没提过返回 None。

判据是"这一页有没有任何支持格式的产物文件"（用户 2026-11-21：
已提取 + 参数没变 ⇒ 切回这页不得二次提取）：先认面板当前 ext，
再按 :data:`_PRODUCT_EXTS` 兜底扫其余格式。于是换过「输出格式」
（或面板值与批量那次不一致）时，旧格式那份照常复用——不会同名
再造一份、也不会把同一页喂给下游两次。

##### `current_display_path() -> Path | None`

当前大图显示的是**已提取产物**时返回它的路径；PDF 渲染页没有文件。

「编辑 → 下载/打印图片」只对真实文件开放（虚拟页返回 None ⇒ 菜单置灰）。

##### `refresh_page(path_text: str) -> None`

某页产物文件被覆盖（编辑器完成/缩略图重生成）：重载当前页大图。

``show_edited_image`` 在本控件上没有 ``apply_edited_image``，会退到
这里；按路径匹配**当前页的产物**才动，其余页不打扰。

---

## `desktop.components.viewers.hint_banner`

源码：[`desktop/components/viewers/hint_banner.py`](../../desktop/components/viewers/hint_banner.py)

画布顶部的**红框提示条**（用户 2026-11-12）。

需求："检测版框区域，可以红线提示用户可以手动调整框类型和画框，可以放在
中间图片顶部"。

它解决的问题是**可发现性**：预览上能拖动/缩放/手绘框、右栏能改框类型，这些
能力此前只写在面板的长 tooltip 里，用户根本不知道有。提示条**常驻**在图片
上方（不是转瞬即逝的 InfoBar），用户点 × 认为学会了就永久关掉（本控件实例内
一直关着，换文案也不会再冒出来）。

⚠️ 底色/描边走 ``paintEvent`` 自绘（项目硬规则：界面控件不用样式表），
与 :class:`desktop.components.update_banner.UpdateBanner` 同一套做法。
⚠️ 文案不写在这里：业务层按"这页有没有框 / 是不是人工标注方式"现算后传进来
（唯一实现在 ``desktop/components/box_kinds.py::manual_hint_text``）。

### `class HintBanner(QWidget)`

一行红字提示 + 右侧关闭按钮；没有文案时自动隐藏。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(parent: QWidget \| None=None) -> None` | — |
| `text() -> str` | 当前提示文案（空串 = 没有提示）。 |
| `set_hint(text: str) -> None` | 换一条提示；``text`` 为空则隐藏。 |
| `reset_dismiss() -> None` | 恢复"可以再提示"（宿主若要"每换一本书重新提示一次"就调它）。 |
| `paintEvent(event) -> None` | 自绘淡红底 + 红色圆角描边。 |

##### `set_hint(text: str) -> None`

换一条提示；``text`` 为空则隐藏。

⚠️ 用户关掉过（``_dismissed``）就只记文案不上屏：调用方（每次都跟着
"上屏一页框"重算文案）**不应该**把用户的关闭动作顶掉。

---

## `desktop.components.viewers.image_actions`

源码：[`desktop/components/viewers/image_actions.py`](../../desktop/components/viewers/image_actions.py)

「编辑」菜单里「下载图片 / 打印图片」的通用实现。

菜单层只认页面上的 ``can_edit_* / edit_*`` 四对方法（见 ``desktop/ui/menu.py``），
具体取哪张图由各页面决定。本模块提供两件事：

- :func:`download_image` / :func:`print_image`：与图片预览弹窗同一套存盘/打印行为；
- :class:`ImageEditActionsMixin`：给「左栏就是一个查看器」的模块页直接混入，
  按查看器的当前条目取图。

⚠️ 取图一律走查看器自己的 ``current_display_path()`` / ``current_path()``：
PDF 矢量页这类**没有真实文件**的条目返回 ``None`` ⇒ 菜单项自然置灰，不硬渲。

### `class ImageEditActionsMixin`

给「``self.viewer`` 是当前图来源」的模块页混入下载/打印能力。

子类若当前图不来自 ``self.viewer``（如任务详情页按阶段选查看器），
覆写 :meth:`_edit_image_path` 即可，四对方法不必重写。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `can_edit_download_image() -> bool` | — |
| `can_edit_print_image() -> bool` | — |
| `edit_download_image() -> None` | — |
| `edit_print_image() -> None` | — |

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `load_image(path: str \| Path) -> QImage \| None` | 按路径读整分辨率图（读不到/坏文件返回 ``None``）。 |
| `download_image(image: QImage, stem: str, parent: QWidget \| None, title: str='保存图片') -> Path \| None` | 弹保存对话框并把整分辨率图写到磁盘（PNG/JPEG，与预览弹窗同规则）。 |
| `print_image(image: QImage, parent: QWidget \| None, title: str='打印图片') -> bool` | 把整分辨率图送到打印机：等比铺满可打印区并居中（不拉伸变形）。 |

#### `load_image(path: str | Path) -> QImage | None`

按路径读整分辨率图（读不到/坏文件返回 ``None``）。

用 ``QImageReader`` 而不是 ``QImage(path)``：前者能直接吃到 PNG/JPEG/TIFF
的 EXIF 旋转标记，且对中文路径按 Qt 的文件名规则处理。

---

## `desktop.components.viewers.image_editor.bake`

源码：[`desktop/components/viewers/image_editor/bake.py`](../../desktop/components/viewers/image_editor/bake.py)

耗时任务的**后台线程 + 进度对话框**（从 ``image_editor.py`` 拆出）。

见 ``_BakeWorker`` 的长注释。当前生产代码里暂无耗时烘焙调用，
本模块保留作通用基础设施（自测的崩溃守卫直接覆盖它）。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `wait_cursor()` | 耗时操作期间挂等待光标。 |
| `run_with_progress(parent: QWidget \| None, title: str, label: str, work, params: dict)` | 在后台线程跑 ``work(params, progress)`` 并显示进度对话框。 |

#### `wait_cursor()`

装饰器：`contextlib.contextmanager`

耗时操作期间挂等待光标。

⚠️ 必须 ``processEvents`` 一下，否则光标要等界面回到事件循环才换，
而那时的等待已经结束了（等于没挂）。调用方负责别在里面重入。

#### `run_with_progress(parent: QWidget | None, title: str, label: str, work, params: dict)`

在后台线程跑 ``work(params, progress)`` 并显示进度对话框。

返回工作结果；被用户取消时返回 ``None``。``work`` 必须是**纯计算**
（只用到形参，不碰 Qt 部件/画布），这样才能安全地放进工作线程。
小任务（预估很快）也不亏：线程启动 + 对话框开销在毫秒级。

⚠️ 工作函数**抛异常**时**重新抛出**（``raise worker.error``），
调用方负责弹错误框并退回撤销点。绝不能把它折叠成 ``None`` ——
``None`` 的既定含义是"用户取消"，混同的结果是"点了 20 秒什么都没发生
且无提示"（用户报过的现象，见 :meth:`_BakeWorker.run`）。

⚠️ 本函数**不吞异常、也不留孤儿线程**：整体 ``try/finally``，
``finally`` 里 ``cancel() + wait()``。异常逃出等待循环时若不收尾，
worker 会变成孤儿线程，而它是被 ``parent``（编辑器对话框）持有的 ——
对话框一析构就是 ``QThread: Destroyed while thread is still running``，
**Qt 直接 abort 整个进程**（本项目 ``worker_host`` 已记过这条）。

---

## `desktop.components.viewers.image_editor.canvas.core.assembly`

源码：[`desktop/components/viewers/image_editor/canvas/core/assembly.py`](../../desktop/components/viewers/image_editor/canvas/core/assembly.py)

编辑画布 ``EditorCanvas``：**基座 + 各工具 Mixin 的装配点**。

### `class EditorCanvas(ImageStateMixin, ContextImageMixin, BorderMixin, ViewMixin, ToolsMixin, ZoomMixin, InteractionMixin, OverlayMixin, TextMixin, TransformMixin, DistortionMixin, QGraphicsView)`

编辑画布：滚轮缩放、中/右键拖拽平移、左键按工具交互。

场景坐标 = 图片像素（pixmap 刻意不设 devicePixelRatio，与预览弹窗同
口径）。选区矩形（裁剪）几何全部落在**图片坐标系**，缩放只影响显示。
裁剪不做"拖拽画框"：**默认全选**，拖边收边、拖框内平移图片和选区。

⚠️ 裁剪是**非破坏性**的：这里画的始终是**原图**，收边只是让选区外多一层
变暗的遮罩（``overlay._sync_overlay`` 每帧按选区重算，所以向外拖时那块
区域立刻重新露出来）。真正的 ``QImage.copy`` 由弹窗在**切走裁剪工具 /
点「完成」**时才做（``dialog_commit._commit_crop``）——于是裁剪线在整段
编辑过程中都能来回推拉，而不会被上一次的"落定"顶死在边界上。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(parent=None)` | — |

---

## `desktop.components.viewers.image_editor.canvas.core.border`

源码：[`desktop/components/viewers/image_editor/canvas/core/border.py`](../../desktop/components/viewers/image_editor/canvas/core/border.py)

画布基座：边框 / 场景矩形同步。

### `class BorderMixin(CanvasHost)`

画布基座：边框 / 场景矩形同步。

---

## `desktop.components.viewers.image_editor.canvas.core.context`

源码：[`desktop/components/viewers/image_editor/canvas/core/context.py`](../../desktop/components/viewers/image_editor/canvas/core/context.py)

画布基座：双图编辑的上下文底图。

### `class ContextImageMixin(CanvasHost)`

画布基座：双图编辑的上下文底图。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `set_context_image(image: QImage \| None, offset: QPointF=QPointF(), scale_x: float=1.0, scale_y: float=1.0, rotation: float=0.0) -> None` | 在活动图旁显示可点击切换、但不直接编辑的另一张图。 |
| `context_image_at(scene_pos: QPointF) -> bool` | 返回场景坐标是否命中非活动图片。 |

##### `set_context_image(image: QImage | None, offset: QPointF=QPointF(), scale_x: float=1.0, scale_y: float=1.0, rotation: float=0.0) -> None`

在活动图旁显示可点击切换、但不直接编辑的另一张图。

场景矩形的并集按 :attr:`_context_display_rect` 算。它取图元的实际场景
外接矩形，因此包含版面旋转后的扩展范围；否则旋转图像的角会落在场景
矩形之外，被视口裁掉。

---

## `desktop.components.viewers.image_editor.canvas.core.image`

源码：[`desktop/components/viewers/image_editor/canvas/core/image.py`](../../desktop/components/viewers/image_editor/canvas/core/image.py)

画布基座：装图 / 换图与渲染模式。

### `class ImageStateMixin(CanvasHost)`

画布基座：装图 / 换图与渲染模式。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `set_image(image: QImage \| None, refit: bool=True) -> None` | 装入/替换图片。 |

##### `set_image(image: QImage | None, refit: bool=True) -> None`

装入/替换图片。

``refit=True``（缺省）：重新适应窗口（打开、裁剪、撤销/还原都走这条）。
``refit=False``：**保持当前倍率**——变换提交后画布会长大一点，重新
fit 就等于"每次松手都把图缩小一档"，反复旋转会越转越小（用户报的
"越旋转图形越小"）。所以提交走这条，只换像素、不动视图。

---

## `desktop.components.viewers.image_editor.canvas.core.tools`

源码：[`desktop/components/viewers/image_editor/canvas/core/tools.py`](../../desktop/components/viewers/image_editor/canvas/core/tools.py)

画布基座：工具切换与选区 / 恢复像素。

### `class ToolsMixin(CanvasHost)`

画布基座：工具切换与选区 / 恢复像素。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `set_tool(tool: str) -> None` | 切换工具：裁剪/变换默认全选，其余清选区、换光标。 |
| `provide_restore_pixels(upright: QImage) -> None` | 弹窗把延迟计算的 upright 内容补回来（:meth:`abort_content_restore` |
| `abort_content_restore() -> None` | 放弃恢复会话（sidecar 缺失/损坏/反变换失败）：退回普通会话。 |
| `set_eraser(size: int) -> None` | 设置橡皮擦直径（图片像素）；擦除固定涂白，没有颜色可选。 |
| `selection() -> QRectF \| None` | 当前选区（图片坐标）；不足最小边视为没有。 |
| `reset_selection() -> None` | 选区恢复到整幅图，**像素一个都不动**。 |

##### `provide_restore_pixels(upright: QImage) -> None`

弹窗把延迟计算的 upright 内容补回来（:meth:`abort_content_restore`
的反面）。调用方是 :meth:`TransformMixin._ensure_transform_preview`
发出 ``restore_pixels_requested`` 后被同步回调的弹窗槽——像素一到，
预览就能照常搭起来。

##### `abort_content_restore() -> None`

放弃恢复会话（sidecar 缺失/损坏/反变换失败）：退回普通会话。

延迟供像素模式下框已经按 rect0 挂出来了，这里要把那套"挂起"状态
整体撤掉——框弹回整幅、矩阵归零，与"从来没有 sidecar"一致
（口径：宁可不恢复，也不能错恢复）。

##### `reset_selection() -> None`

选区恢复到整幅图，**像素一个都不动**。

两种场景用：

- 弹窗丢掉一次**待定**裁剪（Ctrl+Z 优先退掉的就是它，参数页也有
  「重置选区」）——像素本来就没被裁，框弹回整幅就等于反悔成功；
- 选区被拖成小于 ``MIN_RECT_EDGE`` 的"废框"时的兜底。

⚠️ 与 :meth:`set_tool` 的差别只在于**不动工具、不清变换预览**，所以
拿它撤销"待定裁剪"是安全的（不会把正在预览的变换一起掀掉）。

---

## `desktop.components.viewers.image_editor.canvas.core.view`

源码：[`desktop/components/viewers/image_editor/canvas/core/view.py`](../../desktop/components/viewers/image_editor/canvas/core/view.py)

画布基座：刷新与绘制。

### `class ViewMixin(CanvasHost)`

画布基座：刷新与绘制。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `refresh() -> None` | 像素被就地改过（擦除）后只刷显示，不动缩放与滚动位置。 |
| `paintEvent(event) -> None` | 整个视口铺**一层素色浅底**，再让场景画上去。 |
| `replace_image(image: QImage) -> None` | 就地换图（尺寸不变的语义，如文字写入）：不动缩放与滚动位置。 |
| `image() -> QImage \| None` | — |
| `tool() -> str` | 当前工具键（``crop``/``transform``/``distort``/``erase``/``text``）。 |
| `image_rect() -> QRectF` | 图片占位（场景坐标；裁剪拖动预览会临时平移）。 |
| `set_source_extent(rect: QRectF) -> None` | 登记**原始文件**在场景坐标里占的矩形，作为裁剪/平移的固定上界。 |
| `source_extent_rect() -> QRectF` | 裁剪框允许达到的最大矩形（**场景坐标**）。 |
| `crop_offset() -> QPointF` | 裁剪工具中图片相对原点的待定位移。 |

##### `paintEvent(event) -> None`

整个视口铺**一层素色浅底**，再让场景画上去。

⚠️ 2026-10-13 用户口径：「去除底层方块格子」。旧版（2026-10-09）
图内铺棋盘格当透明指示、双图模式扩到两图并集当"稳定的底层画布"，
用户最终不要格子了——现在只剩一个纯色底（``CANVAS_OUTSIDE``），
透明区域露的就是它；图片边界仍有纸边细框（``_border``，cosmetic
细线），"哪块是图的地盘"照样分得清，图外与图内同色、不再有格子。

##### `tool() -> str`

装饰器：`property`

当前工具键（``crop``/``transform``/``distort``/``erase``/``text``）。

弹窗侧只读用（例如 ``stroke_started`` 到达时判断该记成"擦除"还是
"扭曲"），刻意不给 setter——换工具一律走 :meth:`set_tool`。

##### `set_source_extent(rect: QRectF) -> None`

登记**原始文件**在场景坐标里占的矩形，作为裁剪/平移的固定上界。

⚠️⚠️ 裁剪框的上界**不能**取 :meth:`image_rect`（用户 2026-10-15
报障「图片裁剪框不应该超过图片外」「斜对角扩张能扩张无限大」）。
``image_rect`` 跟着 ``_crop_offset`` 走，而"框内平移 + 落定"会把
偏移量加进新图尺寸 ⇒ 每循环一次图就大一圈（实测 200×120 →
400×240 → 600×360 线性发散），角手柄再往外拖就把这条发散边界当成
合法上界——"扩张无限大"正是这么来的。

这里把**原文件当初占的那块矩形**记成固定值（与平移无关）。入口
``_trim_transparent_edges`` 收紧过透明边时，收紧后的图被摆在
``(0,0)``，原文件却占 ``(-dx, -dy, 源宽, 源高)`` ⇒ 矩形**带负
原点**，用户正好能把裁剪框拖回原始大小（同一报障的后半句）。

##### `source_extent_rect() -> QRectF`

裁剪框允许达到的最大矩形（**场景坐标**）。

= 图片当前左上角 + :attr:`_source_extent`（后者记的是**原文件相对
收紧后图片**的矩形：入口 ``_trim_transparent_edges`` 裁掉 ``(dx,dy)``
透明边时就是 ``(-dx,-dy, 源宽, 源高)``，没裁过就是 ``(0,0,w,h)``）。

⚠️ 为什么要"位置跟图片走"：框内平移（``crop_move``）会把图片拖到
场景别处，若边界锚在原点，平移后框立刻被夹死／夹空，等于把平移功能
废掉（2026-10-15 用户报障「图片移动被你改没了」）。所以只锁**尺寸**
（原文件宽高，跨轮不累积），位置跟随图片当前左上角。

于是三条同时成立：①框的宽高**恒不超过原文件**；②入口收紧过透明边
时原文件比当前图大 ⇒ 能把框拖回**原始大小**；③框内平移照常可用。

---

## `desktop.components.viewers.image_editor.canvas.core.zoom`

源码：[`desktop/components/viewers/image_editor/canvas/core/zoom.py`](../../desktop/components/viewers/image_editor/canvas/core/zoom.py)

画布基座：缩放适配。

### `class ZoomMixin(CanvasHost)`

画布基座：缩放适配。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `fit(ratio: float \| None=None) -> None` | 适应窗口（整图完整可见）；``ratio`` < 1 时四周留白。 |
| `set_fit_ratio(ratio: float) -> None` | 设「适应窗口」时图片占视口的比例（1.0 = 铺满，< 1 = 四周留白）。 |
| `zoom_in() -> None` | 放大一档（工具栏按钮用；无档位表，连续乘 1.25）。 |
| `zoom_out() -> None` | 缩小一档。 |
| `set_zoom(zoom: float, anchor_view: QPointF \| None=None) -> None` | 锚点缩放（同预览弹窗的 translate 补偿法，缩放不漂移）。 |
| `fit_selection() -> None` | 视图适配当前选区（选区约占视口 80%，四周留出可操作白边）。 |

##### `fit(ratio: float | None=None) -> None`

适应窗口（整图完整可见）；``ratio`` < 1 时四周留白。

留白的做法是把"要装进去的矩形"按比例放大——图片因此只占视口的
``ratio``（缺省 0.8，上下左右各留约 10% 视口）。

⚠️ ``ratio`` 收到**非数**（``bool``）时按缺省处理：``clicked`` 这类
信号会顺手塞一个 ``checked`` 布尔进来，而 ``float(False) == 0.0``
会被夹成下限 ⇒ 图被缩成视口的 1/4（用户 2026-10-08 报障）。
接线侧已用 lambda 挡掉，这里再兜一层，免得以后又有人直接
``button.clicked.connect(canvas.fit)``。

##### `set_fit_ratio(ratio: float) -> None`

设「适应窗口」时图片占视口的比例（1.0 = 铺满，< 1 = 四周留白）。

只在用户**没手动缩放过**时立刻生效——手动缩放是明确意图，不该被悄悄
改掉；但他下次点「适应窗口」或改窗口大小时就按新比例来。

##### `fit_selection() -> None`

视图适配当前选区（选区约占视口 80%，四周留出可操作白边）。

裁剪区收小后松手时调用——选区变小了就要放大查看（用户 20:18 定）。
⚠️ 不填满视口：顶满时选区边界贴着视口边缘，看不到上下文、手柄
也挤在边上不好抓（用户 20:28 定"缩放至选区时留出边距"）。
视图从此锚定选区（``_user_zoomed``），窗口 resize 不再拉回整图。

⚠️⚠️ **受「是否自动缩放画布」开关约束**（2026-10-14 用户报障
「选择一张图片，画布自动缩放，导致选择图片位置发生变化；这个开关
没有生效」）：本方法**直接** ``resetTransform`` + ``scale`` +
``centerOn``，等价于一次 fit ⇒ 开关为假时它也照做，用户勾没勾完全
没区别（实测选区 600×800 时 zoom 从 0.3885 直接翻到 0.7810，整整
一倍，"选择"一下画面就跳）。开关的语义是"**别自动改我的视图**"，
变换链上的 :meth:`TransformMixin._finish_transform_auto_fit` 早已
认它，这里补齐 ⇒ 关闭时不动视图（用户自己滚轮缩放）。

---

## `desktop.components.viewers.image_editor.canvas.distortion`

源码：[`desktop/components/viewers/image_editor/canvas/distortion.py`](../../desktop/components/viewers/image_editor/canvas/distortion.py)

画布 Mixin：GIMP 风格的笔刷扭曲笔划。

拖动时**只累加位移场**（纯加减法，实测 0.08 ms/落点），显示用的预览按
16 ms 节流、每帧只重渲染鼠标这一帧扫过的那一小块；松手时渲染一次
**笔划包围盒**。因此：

- 拖动过程中没有"算不动"的帧；
- 松手提交的成本只跟笔划覆盖了多大面积有关，**与拖动时长无关**（旧实现
  是每个落点都把整个圆盘重采样一遍，一笔 30 秒要 66 秒才算完）。

预览与提交共用同一张场，所以预览看到的就是最终结果（只是分辨率低一档）。

### `class DistortionMixin(CanvasHost)`

局部笔刷形变：拖动走位移场预览，松手只渲染笔划包围盒，每笔一个撤销点。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `set_distortion_options(**options: Any) -> None` | 更新扭曲参数，并将各值限制在界面允许范围内。 |

---

## `desktop.components.viewers.image_editor.canvas.interaction`

源码：[`desktop/components/viewers/image_editor/canvas/interaction.py`](../../desktop/components/viewers/image_editor/canvas/interaction.py)

画布 Mixin：**鼠标/键盘交互**（缩放平移、工具分流、命中与光标）。

从 ``EditorCanvas`` 拆出（2026-10-07）。方法体逐字未改。

### `class InteractionMixin(CanvasHost)`

交互：滚轮/拖拽/悬停光标/命中测试/擦除/裁剪收边。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `resizeEvent(event) -> None` | Qt 事件覆写：尺寸变化时重算布局 / 重新缩放。 |
| `wheelEvent(event) -> None` | Qt 事件覆写：滚轮（缩放 / 滚动）。 |
| `mousePressEvent(event) -> None` | Qt 事件覆写：按下（选中 / 开始拖拽或绘制）。 |
| `mouseMoveEvent(event) -> None` | Qt 事件覆写：移动（拖拽 / 缩放中的实时更新）。 |
| `mouseReleaseEvent(event) -> None` | Qt 事件覆写：松开（提交本次编辑）。 |
| `leaveEvent(event) -> None` | Qt 事件覆写：鼠标移出时恢复常态。 |
| `keyPressEvent(event) -> None` | Qt 事件覆写：键盘操作（如 Delete 删除选中项）。 |

---

## `desktop.components.viewers.image_editor.canvas.overlay`

源码：[`desktop/components/viewers/image_editor/canvas/overlay.py`](../../desktop/components/viewers/image_editor/canvas/overlay.py)

画布 Mixin：**覆盖层装配**（选中框/手柄/橡皮圈等场景项的建与同步）。

从 ``EditorCanvas`` 拆出（2026-10-07）。方法体逐字未改。

### `class OverlayMixin(CanvasHost)`

覆盖层：选中框/手柄/橡皮圈/整幅虚线框的创建与同步。

---

## `desktop.components.viewers.image_editor.canvas.text`

源码：[`desktop/components/viewers/image_editor/canvas/text.py`](../../desktop/components/viewers/image_editor/canvas/text.py)

画布 Mixin：**插入文字块**（就地编辑/整块拖动/样式目标）。

从 ``EditorCanvas`` 拆出（2026-10-07）。方法体逐字未改。

### `class TextMixin(CanvasHost)`

文字工具：造块/移动/焦点/样式目标/清空。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `add_text_block(pos: QPointF, px: int, color: QColor, family: str) -> TextBlockItem` | 在落点放一个可就地编辑的文字块并给它焦点（光标闪烁）。 |
| `text_blocks() -> list[TextBlockItem]` | 画布上所有待插入文字块。 |
| `focused_text_block() -> TextBlockItem \| None` | 正在编辑的文字块（场景焦点项；键盘输入路由用）。 |
| `style_target_block() -> TextBlockItem \| None` | 选项行改样式时作用的那一块：优先正在编辑的，其次"当前样式块"。 |
| `focus_text_block(block: TextBlockItem \| None=None) -> None` | 把键盘焦点还给文字块（颜色面板关掉后接着打字用）。 |
| `clear_text_blocks() -> None` | 清掉所有文字块（插入/换图/关编辑时）。 |

##### `add_text_block(pos: QPointF, px: int, color: QColor, family: str) -> TextBlockItem`

在落点放一个可就地编辑的文字块并给它焦点（光标闪烁）。

⚠️ 顺便把键盘焦点拿回视图：场景焦点项的输入要靠「视图持有键盘
焦点 → keyPressEvent 转发」这条链，视图没焦点时打字全落空。

##### `style_target_block() -> TextBlockItem | None`

选项行改样式时作用的那一块：优先正在编辑的，其次"当前样式块"。

⚠️ 与 :meth:`focused_text_block` 分开是刻意的：点选项行的滑杆/按钮
会抢走键盘焦点，此时"正在编辑"已经没了，但用户**期望**改动仍落在他
刚点的那个文字块上（用户 2026-10-01 报"字号不生效"就是这个原因）。

---

## `desktop.components.viewers.image_editor.canvas.transform`

源码：[`desktop/components/viewers/image_editor/canvas/transform/__init__.py`](../../desktop/components/viewers/image_editor/canvas/transform/__init__.py)

画布 Mixin：**统一变换**（GIMP「Unified Transform」口径）。

（本文件已拆成子包 ``transform/``，仍按原模块路径 ``canvas.transform``
对外导出 ``TransformMixin`` 与全部模块级名字。）

### `class TransformMixin(TransformOptionsMixin, TransformHandlesMixin, TransformPreviewMixin, TransformStateMixin, TransformBackdropMixin, TransformFloatMixin, TransformRestoreMixin, TransformOperationsMixin, TransformPivotMixin, TransformDragMixin, TransformHitMixin, TransformGuidesMixin, CanvasHost)`

按 GIMP 统一变换口径实现的变换 Mixin（实现分散在同包各子模块）。

---

## `desktop.components.viewers.image_editor.canvas.transform.backdrop`

源码：[`desktop/components/viewers/image_editor/canvas/transform/backdrop.py`](../../desktop/components/viewers/image_editor/canvas/transform/backdrop.py)

统一变换：底图 / 纸面 / 剪裁矩形。

### `class TransformBackdropMixin(CanvasHost)`

统一变换：底图 / 纸面 / 剪裁矩形。

---

## `desktop.components.viewers.image_editor.canvas.transform.drag`

源码：[`desktop/components/viewers/image_editor/canvas/transform/drag.py`](../../desktop/components/viewers/image_editor/canvas/transform/drag.py)

统一变换：拖拽开始与应用。

### `class TransformDragMixin(CanvasHost)`

统一变换：拖拽开始与应用。

---

## `desktop.components.viewers.image_editor.canvas.transform.float_preview`

源码：[`desktop/components/viewers/image_editor/canvas/transform/float_preview.py`](../../desktop/components/viewers/image_editor/canvas/transform/float_preview.py)

统一变换：拖动中的浮层快档与落账。

### `class TransformFloatMixin(CanvasHost)`

统一变换：拖动中的浮层快档与落账。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `finish_transform_drag() -> None` | 松手：把预览从"拖动快档"升回**精确档**（与烘焙同一套数学）。 |

##### `finish_transform_drag() -> None`

松手：把预览从"拖动快档"升回**精确档**（与烘焙同一套数学）。

拖动中像素不重采样、变换交给图元（亚毫秒级，见
:meth:`_apply_float_fast`）；松手瞬间图不再动，这一次重采样只做一遍
（用户看不到卡），于是**松手后看到的预览就是烘焙结果**——"预览 ==
烘焙"的判据一点没松。

---

## `desktop.components.viewers.image_editor.canvas.transform.guides`

源码：[`desktop/components/viewers/image_editor/canvas/transform/guides.py`](../../desktop/components/viewers/image_editor/canvas/transform/guides.py)

统一变换：覆盖层 / 焦点环 / 参考线同步。

### `class TransformGuidesMixin(CanvasHost)`

统一变换：覆盖层 / 焦点环 / 参考线同步。

---

## `desktop.components.viewers.image_editor.canvas.transform.handles`

源码：[`desktop/components/viewers/image_editor/canvas/transform/handles.py`](../../desktop/components/viewers/image_editor/canvas/transform/handles.py)

统一变换：手柄局部几何与焦点环。

### `class TransformHandlesMixin(CanvasHost)`

统一变换：手柄局部几何与焦点环。

---

## `desktop.components.viewers.image_editor.canvas.transform.hit`

源码：[`desktop/components/viewers/image_editor/canvas/transform/hit.py`](../../desktop/components/viewers/image_editor/canvas/transform/hit.py)

统一变换：命中测试。

### `class TransformHitMixin(CanvasHost)`

统一变换：命中测试。

---

## `desktop.components.viewers.image_editor.canvas.transform.operations`

源码：[`desktop/components/viewers/image_editor/canvas/transform/operations.py`](../../desktop/components/viewers/image_editor/canvas/transform/operations.py)

统一变换：语义操作入口（移动/旋转/缩放/切变/透视/翻转）。

### `class TransformOperationsMixin(CanvasHost)`

统一变换：语义操作入口（移动/旋转/缩放/切变/透视/翻转）。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `transform_move(dx: float, dy: float) -> None` | 整体平移 ``dx, dy``（图片像素，**视觉方向**）。 |
| `transform_rotate(degrees: float) -> None` | 绕**轴心当前视觉位置**旋转（轴心保持不动）。 |
| `transform_scale(sx: float, sy: float, anchor: QPointF \| None=None) -> None` | 缩放（局部空间，锚点缺省=轴心；sx/sy 是相对当前内容的倍率）。 |
| `transform_scale_axis(edge: str, factor: float, anchor: QPointF \| None=None) -> None` | **单轴**缩放：抓 ``edge``（l/r/t/b）方向的边，只改这一个轴。 |
| `transform_shear(edge: str, k: float) -> None` | 拖边切变：``edge`` 是被抓的边（l/r/t/b），``k`` 是切变系数， |
| `transform_perspective(corner: str, point: QPointF) -> None` | 把 ``corner`` 这个角拖到 ``point``（图片坐标）——投影（透视）。 |
| `transform_flip(horizontal: bool=True) -> None` | 绕选区中心翻转（内容镜像；提交时由弹窗烘焙成一步）。 |

##### `transform_rotate(degrees: float) -> None`

绕**轴心当前视觉位置**旋转（轴心保持不动）。

⚠️ 在**视觉空间**里叠旋转：校正（向后）模式下内容与框也同向转
（旧版直接转 ``_xf`` ⇒ 图片和操作框方向相反，用户 2026-10-09 报障）。

##### `transform_scale_axis(edge: str, factor: float, anchor: QPointF | None=None) -> None`

**单轴**缩放：抓 ``edge``（l/r/t/b）方向的边，只改这一个轴。

这是统一变换相对"只能整体放大缩小"的关键补充：横拉左边=只改宽度、
竖拉上边=只改高度。锚点缺省 = 对边中点（拖动时锚在轴心）。

##### `transform_shear(edge: str, k: float) -> None`

拖边切变：``edge`` 是被抓的边（l/r/t/b），``k`` 是切变系数，
对边为锚（抓右边往下拖 = 内容随 x 增大而下斜）。

##### `transform_perspective(corner: str, point: QPointF) -> None`

把 ``corner`` 这个角拖到 ``point``（图片坐标）——投影（透视）。

四个角各自可动 ⇒ 平面不再是平行四边形：扫描件拍歪、书页中间鼓起
这类"四条边对不上"的情况靠它掰正（GIMP 的透视手柄同款）。

⚠️ 拖成自交 / 塌陷（把角推到对角附近）的那一步会被
:func:`_perspective_step` 判为病态并**丢弃**——保持原样，绝不把
"把内容放大百万倍"的矩阵交给重采样（那会崩，见该函数）。

##### `transform_flip(horizontal: bool=True) -> None`

绕选区中心翻转（内容镜像；提交时由弹窗烘焙成一步）。

⚠️ 在**视觉空间**里叠镜像（``F * 视觉矩阵``）：正向与旧版完全一致；
校正（向后）模式下旧版直接叠 ``_xf``，视觉上变成"先转再绕**原位**
中心镜像"，与拖拽/旋转的视觉口径不一致。

---

## `desktop.components.viewers.image_editor.canvas.transform.options`

源码：[`desktop/components/viewers/image_editor/canvas/transform/options.py`](../../desktop/components/viewers/image_editor/canvas/transform/options.py)

统一变换：选项 / 轴心 / 限制 / 重塑开关。

### `class TransformOptionsMixin(CanvasHost)`

统一变换：选项 / 轴心 / 限制 / 重塑开关。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `set_transform_options(**options) -> None` | 改统一变换的选项；认不出的键直接忽略（同 ``set_distortion_options``）。 |
| `set_transform_about_pivot(about: bool) -> None` | 「从轴心」总开关：三个动作（缩放/切变/透视）一起切。 |
| `set_transform_pivot_op(op: str, on: bool) -> None` | 「从轴心 (Ctrl)」单个动作：勾上后该动作以轴心为锚。 |
| `set_transform_constraint(op: str, on: bool) -> None` | 「限制 (Shift)」单个动作：移动 45° / 缩放等比 / 旋转 15° / |
| `set_transform_reshape(on: bool) -> None` | 「调整范围」模式：拖手柄/边 = 收小变换区域，而不是缩放内容。 |

##### `set_transform_options(**options) -> None`

改统一变换的选项；认不出的键直接忽略（同 ``set_distortion_options``）。

可用的键与取值范围见 ``consts.py``：``interpolation`` / ``clipping`` /
``direction`` / ``guide`` / ``show_preview`` / ``compose_preview`` /
``opacity``（0–100）/ ``constrain``+``value`` / ``pivot_op``+``value`` /
``snap_pivot`` / ``lock_pivot`` / ``auto_fit_canvas``。

##### `set_transform_about_pivot(about: bool) -> None`

「从轴心」总开关：三个动作（缩放/切变/透视）一起切。

保留旧入口（自测与老调用方在用它）；面板上是**三个独立复选框**，
走 :meth:`set_transform_pivot_op`。

##### `set_transform_constraint(op: str, on: bool) -> None`

「限制 (Shift)」单个动作：移动 45° / 缩放等比 / 旋转 15° /
切变贴边 / 透视沿对角线。

##### `set_transform_reshape(on: bool) -> None`

「调整范围」模式：拖手柄/边 = 收小变换区域，而不是缩放内容。

进入时必须丢掉未应用的变换预览——浮层与填白底都是按**旧区域**
快照做的，区域一变它们就与画布对不上了。退出（收边完成/取消
勾选）后保留收小的区域，下一次拖动即以它为变换对象。

---

## `desktop.components.viewers.image_editor.canvas.transform.pivot`

源码：[`desktop/components/viewers/image_editor/canvas/transform/pivot.py`](../../desktop/components/viewers/image_editor/canvas/transform/pivot.py)

统一变换：轴心 / 限制 / 锚点计算。

### `class TransformPivotMixin(CanvasHost)`

统一变换：轴心 / 限制 / 锚点计算。

---

## `desktop.components.viewers.image_editor.canvas.transform.preview`

源码：[`desktop/components/viewers/image_editor/canvas/transform/preview.py`](../../desktop/components/viewers/image_editor/canvas/transform/preview.py)

统一变换：预览浮层建立与收尾。

### `class TransformPreviewMixin(CanvasHost)`

统一变换：预览浮层建立与收尾。

---

## `desktop.components.viewers.image_editor.canvas.transform.restore`

源码：[`desktop/components/viewers/image_editor/canvas/transform/restore.py`](../../desktop/components/viewers/image_editor/canvas/transform/restore.py)

统一变换：内容恢复会话与清理。

### `class TransformRestoreMixin(CanvasHost)`

统一变换：内容恢复会话与清理。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `reset_transform() -> None` | 「重置」：丢弃未应用的变换，选区回到整幅、轴心回到中心。 |
| `transform_pending() -> tuple[QRectF, QTransform, QImage] \| None` | 未应用的变换 ``(选区, 矩阵, 选区像素快照)``；没有则 None。 |
| `consume_content_restore() -> None` | 标记 sidecar 恢复已处理（无数据/失败/完成）：本会话不再触发。 |
| `rearm_content_restore() -> None` | 内容节点仍有效时，允许下次进变换工具**重新触发** sidecar 恢复。 |
| `begin_restored_transform(xf: QTransform, region: QImage \| None=None, rect0: QRectF \| None=None) -> None` | 把恢复出来的矩阵挂成**未触摸**的待定变换（画布保持文件原样）。 |

##### `rearm_content_restore() -> None`

内容节点仍有效时，允许下次进变换工具**重新触发** sidecar 恢复。

恢复会话没拖就切走（切到裁剪没裁/文字/擦除/扭曲——都不改图片边缘），
再切回「统一变换」时 PA1 框要重新挂上（用户 2026-10-10 口径）。
``_content_restore_done`` 是"已处理过"的一次性闸门，这里把它退回；
弹窗重进 ``_on_content_restore_requested`` 时节点数据还在，
重新武装是零成本的（只挂框/矩阵，反变换依旧延迟到首次拖动）。
真裁剪/撤销/翻转已把节点整组作废（``_content_state=None``），
弹窗侧不会走到重挂——这里只管放行信号。

##### `begin_restored_transform(xf: QTransform, region: QImage | None=None, rect0: QRectF | None=None) -> None`

把恢复出来的矩阵挂成**未触摸**的待定变换（画布保持文件原样）。

用户 2026-10-10 口径：「编辑 PB1 图片的时候，正常显示的是 PB1；
执行统一形变的时候，PB1 要作为画布，PA1 要作为可操作的区域恢复」：

* **画布（``_image``）一个像素都不换**：仍是落盘文件 PB1（内容四边形
  PA1 已烘焙在内、四角透明）；
* ``region``（upright 内容，sidecar 反变换产物）成为浮层像素源，
  选区局部矩形＝rect0（upright 整幅）；纸面清空，浮层正好盖在 PB1
  里已烘焙的内容上——视觉与打开时完全一致（零跳变）；
* 矩阵 ``xf``＝**画布系**总量矩阵（弹窗已把 sidecar 的文件系 V 平移
  到 PB1 坐标）：框/手柄/轴心立刻落在 PA1 四边形上（＝上次保存前
  的操作状态）；
* ⚠️ ``_xf_touched`` **保持 False**：用户不再动就没有任何烘焙（切
  工具/「完成」都不重采样，零代次损失）；一旦拖动，走正常挂起→
  烘焙链，烘焙输入＝upright、矩阵＝总量 ⇒ 每次保存只损失一次
  重采样代次。

⚠️⚠️ **延迟供像素**（2026-10-10「切换卡顿」）：``region`` 为 ``None``
时**只**挂矩阵、框（``rect0``＝sidecar 里的 rect0，必传）和轴心——
**不**建预览、**不**算 upright 反变换（那是秒级重活，之前每次进
变换工具都要等它，用户报的正是这个）。像素推迟到第一次建预览
（＝第一次拖动）时由 :meth:`_ensure_transform_preview` 经
``restore_pixels_requested`` 向弹窗要。之前把反变换算好再调
``begin_restored_transform(seed, upright)`` 的旧入口原样可用。

---

## `desktop.components.viewers.image_editor.canvas.transform.state`

源码：[`desktop/components/viewers/image_editor/canvas/transform/state.py`](../../desktop/components/viewers/image_editor/canvas/transform/state.py)

统一变换：待定状态与快照捕获/恢复。

### `class TransformStateMixin(CanvasHost)`

统一变换：待定状态与快照捕获/恢复。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `make_transform_pending() -> None` | **挂起**这次变换：松手后保留预览，等离开工具再烘焙（GIMP 口径）。 |
| `has_pending_transform() -> bool` | 有"已预览但还没烘焙"的变换？（弹窗据此在切工具/完成时收尾） |
| `reset_transform_preview_flags() -> None` | 取消"挂起"标记（松手后不烘焙那一支走这里），矩阵与预览都留着。 |
| `capture_transform_state() -> dict` | 保存当前图层的变换预览，以便切换活动图层时不必烘焙像素。 |
| `restore_transform_state(state: dict \| None) -> None` | 恢复另一图层的挂起预览；不触发变换提交或像素重采样。 |

##### `make_transform_pending() -> None`

**挂起**这次变换：松手后保留预览，等离开工具再烘焙（GIMP 口径）。

⚠️ 这是"能不能实时预览"的关键（用户 2026-10-09 报障）：原来松手就把
整幅重采样一遍（12 MP 约 11 秒），所以只能"最后才看到结果"。现在松手
只是**记下"有东西没应用"**，内容继续由画布上的浮层实时显示——拖动中
连像素都不重采样（见 :meth:`_apply_float_fast`），随便转多少圈都不用等。

**例外**：选区的预览版大到连一帧都出不来时（:meth:`_realtime_budget`）
就退回"松手即烘焙"——宁可慢一次，也不要拖不动的假实时。

---

## `desktop.components.viewers.image_editor.consts`

源码：[`desktop/components/viewers/image_editor/consts.py`](../../desktop/components/viewers/image_editor/consts.py)

图片编辑器的**全部模块级常量**（含工具表 :data:`TOOLS`）。

从 ``image_editor.py`` 拆出（2026-10-07），只放常量，不放逻辑。

### 模块常量

| 名称 | 值 |
| --- | --- |
| UNDO_LIMIT | `12` |
| WHEEL_STEP | `1.15` |
| MIN_RECT_EDGE | `4.0` |
| HANDLE_VIEW_PX | `12.0` |
| EDGE_BAND_VIEW_PX | `8.0` |
| SEL_FIT_RATIO | `0.8` |
| EDIT_FIT_RATIO | `0.8` |
| PIVOT_VIEW_PX | `14.0` |
| ROTATE_SNAP_DEG | `15.0` |
| DISTORT_PREVIEW_PIXELS | `2000000` |
| DISTORT_PREVIEW_TILE | `128` |
| DISTORT_PREVIEW_TILES_PER_TICK | `16` |
| DISTORT_PREVIEW_RENDER_PIXELS | `60000` |
| DISTORT_SYNC_RENDER_PIXELS | `4000000` |
| TRANSFORM_SYNC_RENDER_PIXELS | `250000` |
| TEXT_COLOR_DEFAULT | `"#d32f2f"` |
| SHEAR_AT | `0.75` |
| SIDE_VIEW_PX | `16.0` |
| SHEAR_VIEW_PX | `16.0` |
| CORNER_VIEW_PX | `28.0` |
| PERSP_VIEW_PX | `16.0` |
| PERSP_INSET_VIEW_PX | `0.0` |
| HANDLE_HIT_VIEW_PX | `9.0` |
| CORNER_HIT_VIEW_PX | `13.0` |
| SHEAR_HIT_VIEW_PX | `10.0` |
| PERSP_HIT_VIEW_PX | `8.0` |
| EDGE_HANDLE_MIN_VIEW_PX | `56.0` |
| INTERPOLATION_DEFAULT | `"nohalo"` |
| CLIPPING_DEFAULT | `"adjust"` |
| DIRECTION_DEFAULT | `"forward"` |
| GUIDE_DEFAULT | `"fifths"` |
| PREVIEW_OPACITY_DEFAULT | `100` |
| PANEL_WIDTH | `300` |
| HISTORY_HEIGHT | `150` |
| TRANSFORM_PREVIEW_PIXELS | `500000` |
| CHECKER_STEP | `9` |
| HISTORY_ORIGIN_LABEL | `"打开"` |
| STEP_CROP | `"裁剪"` |
| STEP_TRANSFORM | `"变换"` |
| STEP_ERASE | `"擦除"` |
| STEP_DISTORT | `"扭曲"` |
| STEP_TEXT | `"文字"` |
| STEP_RESET | `"还原"` |
| STEP_FLIP | `"翻转"` |

---

## `desktop.components.viewers.image_editor.content_quad`

源码：[`desktop/components/viewers/image_editor/content_quad.py`](../../desktop/components/viewers/image_editor/content_quad.py)

内容四角节点（quad）sidecar：「统一变换」的可编辑区域随图片落盘。

用户口径（2026-10-10）：图片四顶点 (p1..p4) 经一系列变换变成 (p11..p41)，
保存时把节点数据一起写到旁路文件；二次编辑时读回来，「统一变换」的可编辑
区域就是这四个顶点组成的四边形——**区域之外都是无意义的空白**。这样无论
旋转、保存、再编辑多少轮，编辑的主体永远是内容本身，而不是扩版后的画布。

表示：**(rect0, V)**

- ``rect0``：内容**摆正**（upright）时的矩形（编辑器工作画布，QRectF）；
- ``V``：upright 坐标 → 呈现坐标 的**纯**变换矩阵（不含落盘裁剪的原点
  平移）。落盘文件 = V×rect0 外框的裁剪，原点 o = :func:`quad_frame` 给出，
  所以从文件反推 upright 用 T = V⁻¹∘translate(o)（:func:`upright_image`）。

sidecar 路径 = ``<图片文件>.quad.json``。任何几何语义变化（裁剪、镜像、
clip/aspect 档、历史跳转）都整组作废——**宁可不恢复，也不能错恢复**。

### 模块常量

| 名称 | 值 |
| --- | --- |
| SIDECAR_SUFFIX | `".quad.json"` |
| _VERSION | `1` |

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `quad_path(path: str \| Path) -> Path` | 图片文件的 sidecar 路径：``<图片>.quad.json``（同目录伴随）。 |
| `quad_frame(xf: QTransform, rect: QRectF) -> tuple[int, int, int, int]` | V 把 upright 矩形映出去后的整数外框 ``(ox, oy, w, h)``。 |
| `read_quad(path: str \| Path) -> tuple[QRectF, QTransform] \| None` | 读 sidecar，返回 ``(rect0, V)``；不存在/损坏/病态一律 ``None``。 |
| `write_quad(path: str \| Path, rect: QRectF, xf: QTransform) -> None` | 把 ``(rect0, V)`` 写进 sidecar；写失败静默（节点是增强，不是关键数据）。 |
| `clear_quad(path: str \| Path) -> None` | 删 sidecar（几何语义已变，节点作废）；不存在即无事。 |
| `upright_image(image, rect: QRectF, xf: QTransform, interpolation: str='linear', progress=None, origin_shift: tuple[float, float]=(0.0, 0.0))` | 把落盘文件反变换回**摆正的内容**（upright，rect0 大小）。 |
| `sync_content_quad(path: str \| Path, editor) -> None` | 宿主覆盖图片文件后调用：按编辑器的内容节点状态写/清 sidecar。 |

#### `quad_frame(xf: QTransform, rect: QRectF) -> tuple[int, int, int, int]`

V 把 upright 矩形映出去后的整数外框 ``(ox, oy, w, h)``。

⚠️ 取整口径必须与 ``geometry.transform_region`` 的变换部分**一致**
（对变换后坐标用 ``round``，拖拽平移的浮点尾巴才不会凭空多出一列）。

#### `upright_image(image, rect: QRectF, xf: QTransform, interpolation: str='linear', progress=None, origin_shift: tuple[float, float]=(0.0, 0.0))`

把落盘文件反变换回**摆正的内容**（upright，rect0 大小）。

文件像素 p 对应 upright 坐标 u = V⁻¹(p + o)（o = :func:`quad_frame` 的
原点），所以 source(file)→dest(upright) 的矩阵 = ``V⁻¹ * translate(o)``。

``origin_shift``＝**入口收紧偏移** t（``dialog.__init__`` 装图时裁掉的
透明边宽）：传进来的 ``image`` 是收紧后的 PB1（文件平移 -t），而 o 以
未收紧文件为基准，所以实际原点＝o + t。``rect`` 一律传 rect0 本身
（upright 坐标）。反变换走 ``geometry.warp_region`` 的逐像素反向重采样
（与烘焙同一条数学）；失败/退化返回 ``None``，调用方退回"无节点"模式。

⚠️⚠️ 矩阵是 ``shift * inverse``（**先平移、后逆旋转**，Qt 行向量
"A*B＝先A后B"）：u = V⁻¹(p + o + t) 里的 ``+（o+t)`` 发生在 V⁻¹
**内部**。旧版写成 ``inverse * shift``＝先逆旋转、后平移 ⇒ 摆正结果
整体位移 o − V⁻¹(o)（45° 时实测绿块 4 角采样错 3 个、内容顶被推出
rect0 裁掉——用户报的「PA1 顶部被削去一段」正是它）。

#### `sync_content_quad(path: str | Path, editor) -> None`

宿主覆盖图片文件后调用：按编辑器的内容节点状态写/清 sidecar。

``editor.content_state()`` 返回 ``(rect0, V)`` 或 None；sidecar 任何
异常都**不许**绊倒图片保存本身（节点是增强，不是关键数据）。

---

## `desktop.components.viewers.image_editor.dialog.assembly`

源码：[`desktop/components/viewers/image_editor/dialog/assembly.py`](../../desktop/components/viewers/image_editor/dialog/assembly.py)

``ImageEditorDialog``：**装配点 + 基座 + 收尾**（子包）。

### `class ImageEditorDialog(ToolbarMixin, ToolPagesMixin, UndoMixin, CommitMixin, LayersMixin, LayerSwitchMixin, FinishMixin, QDialog)`

图片编辑器弹窗：顶部功能条 + 中间画布 + 右侧参数面板 + 底部状态栏。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(parent=None, image: QImage \| None=None, save_back: bool=False)` | — |

---

## `desktop.components.viewers.image_editor.dialog.finish`

源码：[`desktop/components/viewers/image_editor/dialog/finish.py`](../../desktop/components/viewers/image_editor/dialog/finish.py)

弹窗收尾：覆盖确认 / 完成 / 释放缓冲。

### `class FinishMixin(DialogHost)`

弹窗收尾：覆盖确认 / 完成 / 释放缓冲。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `release_buffers(keep_result: bool=False) -> None` | 释放**整图级**缓冲（原图/当前图/撤销与重做快照/upright 缓存）。 |
| `closeEvent(event) -> None` | 关闭时清理画布引用。 |
| `result_image() -> QImage \| None` | 编辑结果（无图时 None；是否采纳由调用方的 exec 结果决定）。 |

##### `release_buffers(keep_result: bool=False) -> None`

释放**整图级**缓冲（原图/当前图/撤销与重做快照/upright 缓存）。

为什么必须有（2026-10-13「程序内存越来越大」）：编辑器的缓冲全是
原分辨率整图——``_original`` + ``_image`` 两份，外加撤销栈最多
``UNDO_LIMIT`` 份整图快照（大图下可达 GB 级）。编辑器是 QDialog、
由宿主长期持有，只 close 不销毁的话这些像素**一直驻留**，跨任务
都不释放。宿主在结果消费完（或弹窗整体关闭）后调用本方法即可放掉。

``keep_result=True``：保留 ``_image``（后台应用完成链用——宿主约定
「关窗后仍可取 ``result_image()``」，见 ``image_editor_saveback``
自测）。其余整图缓冲照放：撤销栈 + 原图 + upright 才是大头。

⚠️ ``keep_result=False``（默认）时结果即作废：只能在"不再需要
``result_image()``"之后调用。

##### `closeEvent(event) -> None`

关闭时清理画布引用。

撤销栈是**整图快照**，大图下最多 12 份（见 ``UNDO_LIMIT``），
关窗后必须释放，不能靠 Python GC（Qt 侧 C++ 对象不由引用计数托管）。

⚠️ 只有**未采纳**的关闭（X / Esc / reject）能在这里直接放缓冲：
accept() 的关闭不触发 closeEvent，而调用方在 ``exec()`` 返回后还要
读 ``result_image()``——采纳路径的释放由调用方消费完结果后显式调
:meth:`release_buffers`（或后台应用链在 ``_on_async_apply_done``
里兜底）。

---

## `desktop.components.viewers.image_editor.dialog.layer_switch`

源码：[`desktop/components/viewers/image_editor/dialog/layer_switch.py`](../../desktop/components/viewers/image_editor/dialog/layer_switch.py)

多图编辑：右侧图层切换器与换层。

### `class LayerSwitchMixin(DialogHost)`

多图编辑：右侧图层切换器与换层。

---

## `desktop.components.viewers.image_editor.dialog.layers`

源码：[`desktop/components/viewers/image_editor/dialog/layers.py`](../../desktop/components/viewers/image_editor/dialog/layers.py)

多图编辑：图层状态 / 原点 / 切换画布。

### `class LayersMixin(DialogHost)`

多图编辑：图层状态 / 原点 / 切换画布。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `configure_multiple_images(items: list[dict]) -> None` | 把拼版源图装入同一编辑器画布，并以点击切换活动图片。 |

---

## `desktop.components.viewers.image_editor.dialog_commit`

源码：[`desktop/components/viewers/image_editor/dialog_commit/__init__.py`](../../desktop/components/viewers/image_editor/dialog_commit/__init__.py)

``ImageEditorDialog`` Mixin：**工具提交**（子包）。

### `class CommitTransformMixin(DialogHost)`

统一变换的提交 / 后台烘焙 / 翻转。

### `class CommitMixin(CommitTransformMixin, ToolTransitionMixin, CropCommitMixin, ContentCommitMixin, AsyncApplyMixin, TextCommitMixin, DialogHost)`

把画布上的临时状态烘焙进当前图像（含后台烘焙与失败提示）。

---

## `desktop.components.viewers.image_editor.dialog_commit.async_apply`

源码：[`desktop/components/viewers/image_editor/dialog_commit/async_apply.py`](../../desktop/components/viewers/image_editor/dialog_commit/async_apply.py)

「完成」的后台应用与取消。

### `class AsyncApplyMixin(DialogHost)`

「完成」的后台应用与取消。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `apply_in_progress() -> bool` | 「完成」的**后台应用**是否进行中（宿主在 ``exec()`` 返回后分流）。 |

##### `apply_in_progress() -> bool`

「完成」的**后台应用**是否进行中（宿主在 ``exec()`` 返回后分流）。

True = 编辑器已关、烘焙+写底片在工作线程里跑；宿主不要再走
``result_image()`` → 写盘那条同步路（图还没烘出来），改接
``apply_completed`` / ``apply_failed`` 信号收尾（2026-10-10）。

---

## `desktop.components.viewers.image_editor.dialog_commit.content`

源码：[`desktop/components/viewers/image_editor/dialog_commit/content.py`](../../desktop/components/viewers/image_editor/dialog_commit/content.py)

工具提交：内容四角节点恢复会话。

### `class ContentCommitMixin(DialogHost)`

工具提交：内容四角节点恢复会话。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `content_state()` | 内容节点 ``(rect0, V)``；None = 无节点（宿主据此写/清 sidecar）。 |

---

## `desktop.components.viewers.image_editor.dialog_commit.crop`

源码：[`desktop/components/viewers/image_editor/dialog_commit/crop.py`](../../desktop/components/viewers/image_editor/dialog_commit/crop.py)

工具提交：裁剪。

### `class CropCommitMixin(DialogHost)`

工具提交：裁剪。

---

## `desktop.components.viewers.image_editor.dialog_commit.state`

源码：[`desktop/components/viewers/image_editor/dialog_commit/state.py`](../../desktop/components/viewers/image_editor/dialog_commit/state.py)

后台应用进行中的编辑器强引用表（从 ``dialog_commit.py`` 拆出）。

### 模块常量

| 名称 | 值 |
| --- | --- |
| _ACTIVE_APPLIES | `[]` |

---

## `desktop.components.viewers.image_editor.dialog_commit.text`

源码：[`desktop/components/viewers/image_editor/dialog_commit/text.py`](../../desktop/components/viewers/image_editor/dialog_commit/text.py)

工具提交：文字块。

### `class TextCommitMixin(DialogHost)`

工具提交：文字块。

---

## `desktop.components.viewers.image_editor.dialog_commit.tool_transition`

源码：[`desktop/components/viewers/image_editor/dialog_commit/tool_transition.py`](../../desktop/components/viewers/image_editor/dialog_commit/tool_transition.py)

大图切走统一变换的后台过渡。

### `class ToolTransitionMixin(DialogHost)`

大图切走统一变换的后台过渡。

---

## `desktop.components.viewers.image_editor.dialog_pages`

源码：[`desktop/components/viewers/image_editor/dialog_pages.py`](../../desktop/components/viewers/image_editor/dialog_pages.py)

``ImageEditorDialog`` Mixin：**各功能的参数页**（右侧面板里那一块）。

每个功能一张竖排参数页（裁剪/变换/扭曲/擦除/文字）。（从
``image_editor/dialog.py`` 拆出，2026-10-07；2026-10-08 由"横向选项行"改成
"右侧面板竖排"，并**删掉三个单步确认按钮**——「应用裁剪」「应用变换」
「插入文字」：裁剪改为**非破坏性**（松手只记选区，切走功能/「完成」才落定），
文字块本身就是画布预览，见 ``canvas/interaction.py`` 的
``crop_selection_changed`` 与 ``_set_tool`` 里的自动提交。）

### `class ToolPagesMixin(DialogHost)`

每个功能右侧的参数面板（裁剪/变换/扭曲/擦除/文字）。

---

## `desktop.components.viewers.image_editor.dialog_toolbar`

源码：[`desktop/components/viewers/image_editor/dialog_toolbar.py`](../../desktop/components/viewers/image_editor/dialog_toolbar.py)

``ImageEditorDialog`` Mixin：**顶部功能条 + 右侧参数面板 + 状态栏**。

布局（2026-10-08 重排，用户定：「顶部是功能选择，右侧是每个功能的相关参数
面板」）::

    ┌──────────────────────────────────────────────────────┐
    │ 撤销 重做 还原 │ 缩小 放大 适应窗口 │        │  完成   │  ← _build_toolbar_row 上半
    ├──────────────────────────────────────────────────────┤
    │ 裁剪  变换  扭曲  擦除  文字                          │  ← _build_toolbar_row 下半
    ├───────────────────────────────┬──────────────────────┤
    │                               │  裁剪                │
    │          画布                  │  （提示）            │
    │                               │  ── 参数（随功能换）── │
    │                               │  ── 编辑历史 ──────── │
    ├───────────────────────────────┴──────────────────────┤
    │ 状态提示                                    200×120px │
    └──────────────────────────────────────────────────────┘

旧版把工具按钮挤在动作行、参数挤在第二行横向排——一行摆不下时左侧按钮被
挤出窗口（用户截图报过），而且参数一多就横向溢出。现在动作行只放全局动作、
功能单独一行、参数竖排在右侧固定宽度面板里。

（原「左侧工具竖排 + 第二行选项」版从 ``image_editor/dialog.py`` 拆出，
2026-10-07。）

### `class ToolbarMixin(DialogHost)`

顶部功能条、右侧参数面板、底部状态提示。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `set_tool_visible(tool: str, visible: bool) -> None` | 设置某个功能按钮是否显示（宿主可按场景隐藏不适用功能）。 |

---

## `desktop.components.viewers.image_editor.dialog_undo`

源码：[`desktop/components/viewers/image_editor/dialog_undo.py`](../../desktop/components/viewers/image_editor/dialog_undo.py)

``ImageEditorDialog`` Mixin：**撤销栈 + 步骤历史**。

快照入栈/撤销/重做/全部复位，以及右侧「编辑历史」面板的同步与点选跳转。
（从 ``image_editor/dialog.py`` 拆出，2026-10-07；2026-10-08 加**步骤名**与
历史面板——用户要"记录步骤数据、Ctrl+Z 撤销上一步、可点选回退"。）

数据模型（三个列表，靠索引对齐）
--------------------------------

``_undo`` 存的是**变更前**的整图快照，``_redo`` 存撤销时吐出来的状态，
``_image`` 永远是"当前"。于是**时间轴**是：

```text
节点 0 .. U            U+1 .. N
_undo[0..U-1] + _image + reversed(_redo)
```

``_labels[i]`` 是**把 ``_undo[i]`` 这一步的状态改掉的那一步的名字**（也就是
"节点 i → 节点 i+1"这一步）。因此：

- ``len(_labels) == len(_undo) + len(_redo)`` —— 不变量，撤销/重做只挪光标；
- 节点 ``t``（``t>=1``）的名字 = ``_labels[t-1]``；
- 节点 ``0`` 的名字 = ``_origin_label``：正常是"打开"，而**栈被截断**（超过
  ``UNDO_LIMIT`` 丢掉了最老的状态）之后，它变成被丢掉那一步的名字——那一格
  已经不是原始图了，还写"打开"就是骗人。

⚠️ 只改 ``_undo``/``_redo`` 而不动 ``_labels``（或反过来）会让历史面板与
真实状态错位：点某一格跳过去的图不是那一格标的步骤。所有改动都收敛在
:meth:`_push_undo` / :meth:`_undo_now` / :meth:`_redo_now` / :meth:`_reset_all`。

### `class UndoMixin(DialogHost)`

快照入栈/撤销/重做/全部复位 + 步骤历史。

---

## `desktop.components.viewers.image_editor.distortion`

源码：[`desktop/components/viewers/image_editor/distortion.py`](../../desktop/components/viewers/image_editor/distortion.py)

图片扭曲变换的像素级算法：**位移场累积 + 区域重采样**。

## 为什么不再"逐落点重采样"

GIMP 风格笔刷扭曲沿鼠标轨迹落下密集的笔刷。旧实现是**每个落点都把整个
笔刷圆盘重采样一遍**，而落点间距只有笔刷直径的 ~1/10 ⇒ 相邻圆盘重叠 ~90%，
同一片像素被反复重采样。实测（3000×4000 扫描件、笔刷 117、拖 30 秒）：

- 单次落点重采样 **9.7 ms**，一笔累计 ~3600 个落点 ⇒ 松手后要 **66 秒** 才出结果；
- 计算量正比于**拖动时长**，越拖越慢，最后把程序顶死（用户报的"崩溃"）。

## 现在：两段式

1. :func:`plan_stroke_stamps` 把鼠标轨迹重采样成等距落点（**唯一一份**，
   预览与提交共用）；
2. :class:`StrokeField` 把每个落点的**作用**（位移量 / 混合量）**累加**进场：
   纯加减法，实测 **0.08 ms/落点**，比逐点重采样快两个数量级；
3. :func:`render_field_region` 把场作用到笔划起点图上，**只重采样非零区域**
   并分块处理。

于是松手提交的成本只跟"这一笔覆盖了多大面积"有关，**与拖动时长解耦**：
拖 3 秒和拖 3 分钟一样快。同一次 30 秒拖动实测 66 s → **~1 s**。

## 语义

位移场是"逐落点重采样"在落点间距趋于 0 时的极限，也正是 GIMP/PS 变形笔刷
的标准做法：叠加的是**位移**，而不是反复重采样已经变形的像素——因此不会像
旧实现那样在软笔刷下越拖越"漂"。**单落点**没有叠加，结果与旧实现逐像素一致
（:func:`apply_distortion_stamp` 即"只含一个落点的笔划"）。

NumPy 是项目已有依赖，延迟到首次用到时导入，避免打开编辑器时增加启动开销。

### 模块常量

| 名称 | 值 |
| --- | --- |
| DISTORT_FIELD_PIXELS | `2000000` |
| RENDER_CHUNK_PIXELS | `400000` |

### `class StrokeSampler`

把鼠标轨迹**增量**重采样成等距落点（间距 = 笔刷直径 × ``spacing%``）。

第一条落点位移恒为 ``(0, 0)``：径向/旋涡类模式落笔就要生效（``move``
因为位移为零自然没有影响）。``carry`` 跨段累计，所以分段喂和一次喂
得到的落点序列完全一样。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(size: int, spacing: int) -> None` | — |
| `start(point: Any) -> list[tuple[float, float, float, float]]` | 落笔：记录起点并给出第一个落点（零位移）。 |
| `extend(point: Any) -> list[tuple[float, float, float, float]]` | 接过鼠标新位置，返回这一段新产生的落点。 |
| `flush() -> list[tuple[float, float, float, float]]` | 收笔：把最后一个鼠标位置补成落点（没走出去就不补）。 |

##### `extend(point: Any) -> list[tuple[float, float, float, float]]`

接过鼠标新位置，返回这一段新产生的落点。

``_carry`` 是**距上一个落点已经走过的距离**（0 ≤ carry < step），
跨段累计，所以分段喂和一次喂得到的落点序列完全一样。

⚠️ 这里的记账必须写成 ``carry = length - (needed - step)``：``needed``
是本段内"下一个落点距段首的距离"。旧写法把已经用掉的旧 ``carry``
又加回一次，于是 ``carry`` 随每一段**单调增长**；一旦 ``carry > step``，
``step - carry`` 变负、循环每段空转 ``carry/step`` 次，抛出成百个
远在天边的假落点（实测拖 30 秒后每段 184 个、脏区 2000 图像 px）——
这正是"拖得越久越卡、最后崩溃"的机制性原因。

### `class StrokeField`

一笔形变累积出来的场（图像坐标，可降采样）。

- 几何模式累加 ``disp_x`` / ``disp_y``（采样点该往哪偏多少像素）；
- 混合模式累加 ``mix``（0~1，把多少比例的"笔划起点内容"混回来）。

``x0/y0/x1/y1`` 是**非零区域**（图像坐标）：渲染只看这一块——这正是
"提交成本与拖动时长解耦"的关键。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(width: int, height: int, mode: str, np: Any=None, budget: int=DISTORT_FIELD_PIXELS) -> None` | — |
| `empty() -> bool` | 这一笔有没有真落过笔（没落过就不必渲染）。 |
| `add_stamp(cx: float, cy: float, dx: float, dy: float, size: int, hardness: int, strength: int) -> None` | 把一个笔刷落点的作用累加进场（纯加减法，笔刷外补零）。 |
| `active_rect(width: int, height: int) -> tuple[int, int, int, int] \| None` | 非零区域换算回图像像素矩形（外扩 2 px 兜住跨边界的取样点）。 |

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `plan_stroke_stamps(points: list[tuple[float, float]], size: int, spacing: int) -> list[tuple[float, float, float, float]]` | 把整条鼠标轨迹重采样成等距落点，返回 ``[(cx, cy, dx, dy), ...]``。 |
| `build_stroke_field(width: int, height: int, stamps: list[tuple[float, float, float, float]], size: int, hardness: int, strength: int, mode: str, budget: int=DISTORT_FIELD_PIXELS) -> StrokeField` | 按等距落点建出整笔的形变场（纯计算，可安全放进工作线程）。 |
| `render_field_region(dest_pixels: Any, dest_rect: tuple[int, int, int, int], src_pixels: Any, src_origin: tuple[float, float], field: StrokeField, scale: float, interpolation: str, np: Any, restore_pixels: Any=None, restore_origin: tuple[float, float]=(0.0, 0.0), progress: Any=None) -> None` | 把场作用到 ``src_pixels``，只写 ``dest_pixels`` 的 ``dest_rect`` 区域。 |
| `render_stroke_field(image: QImage, field: StrokeField, interpolation: str, restore_image: QImage \| None=None, progress: Any=None) -> QImage` | 把场作用到 ``image`` 上，返回新图（非零区域之外逐像素不变）。 |
| `render_rect_into(image: QImage, origin: QImage, field: StrokeField, scale: float, rect: tuple[int, int, int, int], interpolation: str) -> None` | 把 ``rect``（预览图自己的像素下标）按场重渲染进 ``image``（实时预览用）。 |
| `apply_distortion_stamp(image: QImage, center_x: float, center_y: float, delta_x: float, delta_y: float, size: int, hardness: int, strength: int, mode: str, interpolation: str, restore_image: QImage \| None=None) -> None` | 原地应用一次笔刷采样（= 只含一个落点的笔划）。 |

#### `plan_stroke_stamps(points: list[tuple[float, float]], size: int, spacing: int) -> list[tuple[float, float, float, float]]`

把整条鼠标轨迹重采样成等距落点，返回 ``[(cx, cy, dx, dy), ...]``。

一次性入口；拖动过程中用的是 :class:`StrokeSampler`（同一个算法，
落点一边拖一边攒，不必在松手时回放整条路径）。

#### `render_field_region(dest_pixels: Any, dest_rect: tuple[int, int, int, int], src_pixels: Any, src_origin: tuple[float, float], field: StrokeField, scale: float, interpolation: str, np: Any, restore_pixels: Any=None, restore_origin: tuple[float, float]=(0.0, 0.0), progress: Any=None) -> None`

把场作用到 ``src_pixels``，只写 ``dest_pixels`` 的 ``dest_rect`` 区域。

``dest_rect`` 是**目标缓冲自己的像素下标**；``scale`` = 目标像素 / 图像
像素（预览用缩小图 < 1，全分辨率提交 = 1）。``src_pixels`` 与目标同尺度，
``src_origin`` 是它左上角对应的图像坐标。只重采样非零区域，且按
:data:`RENDER_CHUNK_PIXELS` 分块，临时内存有界。

#### `render_stroke_field(image: QImage, field: StrokeField, interpolation: str, restore_image: QImage | None=None, progress: Any=None) -> QImage`

把场作用到 ``image`` 上，返回新图（非零区域之外逐像素不变）。

纯计算入口，可安全放进工作线程；``progress(done, total)`` 返回 ``False``
即中止（已写的分块保留，调用方按需丢弃）。

#### `render_rect_into(image: QImage, origin: QImage, field: StrokeField, scale: float, rect: tuple[int, int, int, int], interpolation: str) -> None`

把 ``rect``（预览图自己的像素下标）按场重渲染进 ``image``（实时预览用）。

``image`` 是降采样的预览图、``origin`` 是笔划起点图（同尺度）。**每次都
从起点图重算整片**，所以同一片区域被后续落点反复覆盖也不会累积出错
——旧实现"就地改预览像素"在重叠区域会越描越花。

⚠️ 按**精确脏矩形**渲染，不要改成"先凑成整块 128×128 瓦片再渲染"：
一次落点的脏区通常只有 ~50×60 px，按瓦片渲染等于多算 10 倍（实测每帧
10 ms 里有 9 ms 是这么浪费掉的）。

#### `apply_distortion_stamp(image: QImage, center_x: float, center_y: float, delta_x: float, delta_y: float, size: int, hardness: int, strength: int, mode: str, interpolation: str, restore_image: QImage | None=None) -> None`

原地应用一次笔刷采样（= 只含一个落点的笔划）。

单落点没有叠加，结果与"逐落点重采样"的旧实现**逐像素一致**；只读写
笔刷圆盘那一小块，因此可以在一笔里反复调用而不用整图拷贝。

---

## `desktop.components.viewers.image_editor.geometry`

源码：[`desktop/components/viewers/image_editor/geometry.py`](../../desktop/components/viewers/image_editor/geometry.py)

图片编辑器的**纯几何/变换数学**与图像合成原语（无 Qt 部件依赖）。

从 ``image_editor.py`` 拆出（2026-10-07）。这里只做像素与矩阵运算，
不碰 QWidget / 画布状态，因此可被任何宿主复用（含后台线程）。

### 模块常量

| 名称 | 值 |
| --- | --- |
| WARP_MAX_PIXELS | `40000000` |
| ABSURD_COORD | `100000000.0` |
| _WARP_CHUNK_PIXELS | `400000` |

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `clamp_rect(rect: QRectF, bounds: QRectF) -> QRectF` | 把矩形夹进边界内（先平移、超界再缩边）；空矩形原样返回。 |
| `rotate_about(point: QPointF, degrees: float) -> QTransform` | 绕 ``point`` 旋转 ``degrees``（正=顺时针）。 |
| `scale_about(point: QPointF, sx: float, sy: float) -> QTransform` | 绕 ``point`` 缩放（sx/sy 为 0 会退化，调用方保证非零）。 |
| `shear_about(point: QPointF, sh: float, sv: float) -> QTransform` | 绕 ``point`` 切变：水平 sh（x 随 y 斜切）、垂直 sv（y 随 x 斜切）。 |
| `quad_to_quad_transform(src, dst) -> QTransform \| None` | ``src`` 四点 → ``dst`` 四点的**投影**变换（同序、顺时针逆时针都行）。 |
| `flip_transform(rect: QRectF, horizontal: bool) -> QTransform` | 绕 ``rect`` 中心做水平/垂直翻转（统一变换面板的「翻转」）。 |
| `quad_point(corners, u: float, v: float) -> QPointF` | 四边形的双线性插值点；``corners`` = ``(tl, tr, br, bl)``（或同序四元组）。 |
| `mapped_bounds(xf: QTransform, rect: QRectF, limit: int=WARP_MAX_PIXELS) -> tuple[int, int, int, int] \| None` | ``xf`` 把 ``rect`` 这张矩形映出去后，落在哪个整数外框里。 |
| `warp_region(region: QImage, xf: QTransform, interpolation: str='linear', progress=None) -> tuple[QImage, int, int] \| None` | 把 ``region`` 按 ``xf`` 重采样成一张新图（``xf``：区域坐标 → 输出坐标）。 |
| `center_crop_aspect(image: QImage, width: int, height: int) -> QImage` | 把 ``image`` **居中**裁成 ``width:height`` 这个长宽比（居中不动内容）。 |
| `warp_placement(region: QImage, xf: QTransform, interpolation: str, progress=None) -> tuple[QImage, int, int] \| None` | ``region`` 按 ``xf`` 重采样（``xf``：区域局部坐标 → 输出坐标）。 |
| `compose_transform(image: QImage, rect: QRectF, xf: QTransform, region: QImage, grow: bool=False, interpolation: str='smooth', progress=None) -> Any` | 把「选区内容经 ``xf`` 变换」合成进图片——**预览与烘焙共用的唯一实现**。 |
| `bake_transform(image: QImage, rect: QRectF, xf: QTransform, region: QImage, grow: bool=False, interpolation: str='smooth') -> Any` | 旧名保留：等价于 :func:`compose_transform`（对外 API 不变）。 |
| `transform_region(image: QImage, rect: QRectF, xf: QTransform)` | ``grow`` 模式的目标画布：``(ox, oy, width, height)``。 |
| `draw_text(image: QImage, pos: QPointF, text: str, px: int, color: QColor, family: str \| None=None) -> QImage` | 在 ``pos``（文字块左上角）画文字（可多行，行距 1.25 倍）；空文本原样返回。 |

#### `quad_to_quad_transform(src, dst) -> QTransform | None`

``src`` 四点 → ``dst`` 四点的**投影**变换（同序、顺时针逆时针都行）。

统一变换的"透视"手柄靠它：把当前四边形整体映到"挪了一个角"的新四边形。
四点退化（共线 / 重合）时 ``quadToQuad`` 失败，这里返回 ``None``——
调用方把这一步当"没发生"，不要留下一个把内容甩到无穷远的矩阵。

#### `quad_point(corners, u: float, v: float) -> QPointF`

四边形的双线性插值点；``corners`` = ``(tl, tr, br, bl)``（或同序四元组）。

``u/v`` ∈ [0, 1]：``(0,0)`` = tl、``(1,1)`` = br。参考线、角点与
"框内/框外"判定都要按**变形后的四边形**插值，不能拿原矩形算。

#### `mapped_bounds(xf: QTransform, rect: QRectF, limit: int=WARP_MAX_PIXELS) -> tuple[int, int, int, int] | None`

``xf`` 把 ``rect`` 这张矩形映出去后，落在哪个整数外框里。

``rect`` 必须用**与 ``xf`` 同域**的坐标（``xf`` 的输入系）。返回
``(x0, y0, x1, y1)``（**含两端**，与 :func:`warp_region` 里那段同口径）。

⚠️⚠️ **返回 ``None`` 表示"这个外框根本不能用"，调用方一律"宁可不画"**：
坐标非有限（投影在 w→0 处把角甩到无穷远）、坐标大到天文数字
（``ABSURD_COORD``；近共线投影实测到 1e9）、或外框像素数超过 ``limit``。

⚠️ 这是**唯一**该拿来做"尺寸闸门"的判据：这是本项目里崩溃的直接来源——
2026-10-09 用户把透视角拖到对角附近，``warp_region`` 已经拒绝了（超 40 MP），
但 :func:`warp_placement` 的 QPainter 兜底没挡，``QImage(2.18e9, 1.49e9)``
直接 OverflowError（另一路 ``compose_transform(grow=True)`` 的
``QImage(width, height)`` 同病）。**别在各处另写一遍 min/max/floor/ceil**。

#### `warp_region(region: QImage, xf: QTransform, interpolation: str='linear', progress=None) -> tuple[QImage, int, int] | None`

把 ``region`` 按 ``xf`` 重采样成一张新图（``xf``：区域坐标 → 输出坐标）。

返回 ``(新图, x, y)``，``(x, y)`` = 新图左上角在**输出坐标系**里的位置。
取不到 numpy / 变换退化 / 目标尺寸离谱时返回 ``None``，调用方退回
QPainter 平滑路径（旧行为）。

``progress(done, total)`` 是可选的进度回调（后台烘焙用）；返回 ``False``
表示用户取消，本函数**立刻返回 ``None``**（半成品不返回，免得算出一张
缺一块的图）。逐行分块算，所以取消能在一帧之内生效。

做法是**反向映射**：对每个目标像素求它在源块里的浮点坐标再采样。所以
透视（投影）变换也天然支持——QPainter 的投影绘制是近似的，而这里
逐像素精确，烘焙结果与预览框的角点严格对应。

#### `center_crop_aspect(image: QImage, width: int, height: int) -> QImage`

把 ``image`` **居中**裁成 ``width:height`` 这个长宽比（居中不动内容）。

统一变换面板的「裁剪到原比例」用它：先按「调整」让画布跟着内容长，再拿
原始尺寸的长宽比居中裁回来——结果尺寸可能比原图大也可能小，但**比例
不变**（GIMP 的 "Crop to original aspect ratio" 同口径）。

``width/height`` 非法或图是空的时原样返回（宁可不动，也不裁出 0 像素）。

#### `warp_placement(region: QImage, xf: QTransform, interpolation: str, progress=None) -> tuple[QImage, int, int] | None`

``region`` 按 ``xf`` 重采样（``xf``：区域局部坐标 → 输出坐标）。

返回 ``(新图, x0, y0)``，``(x0, y0)`` = 新图左上角在**输出坐标系**里的位置；
**用户取消返回 ``None``**（宁可整步作废，也不交付一张缺一块的图）。

⚠️ 这是烘焙的**唯一**像素入口（预览与提交共用同一条数学）。以前还有一条
"``interpolation="smooth"`` 就直接 ``painter.setTransform(xf)`` +
``drawImage(rect, region)``"的 QPainter 兜底路径，实测**内容整体漂移约
10px**：``QPainter.drawImage(rect, image)`` 在带变换的 painter 下并不等价
于 ``map(rect)``（平移量会被加回去、旋转会绕错原点），而且它只支持仿射、
投影（透视）会被 Qt 近似掉。现在统一走逐像素反向重采样，结果与画布上的
预览框严格一致。

只有"取不到 numpy"这一种极端情况才退回 QPainter 平滑档——那时只保证
看得见，不保证与框严格对齐。⚠️ "病态矩阵 / 外框离谱"**不算**这一种：
退回去的那条路自己也要先过 :func:`mapped_bounds`，过不了就返回空图。

#### `compose_transform(image: QImage, rect: QRectF, xf: QTransform, region: QImage, grow: bool=False, interpolation: str='smooth', progress=None) -> Any`

把「选区内容经 ``xf`` 变换」合成进图片——**预览与烘焙共用的唯一实现**。

⚠️ 返回类型刻意标成 ``Any``（**多形态返回值**，见下）：
``grow=False`` 返 ``QImage``、``grow=True`` 返 ``(QImage, (ox, oy))``。
标成联合类型会让 ``image, _origin = compose_transform(..., grow=True)``
这种解包报错（联合里含 QImage，QImage 不可迭代）。

``interpolation`` 是统一变换面板的「插值」档位（``nohalo`` / ``linear`` /
``cubic`` / ``nearest`` / ``smooth``），交给 :func:`warp_placement` 的
逐像素反向重采样档位。

``progress(done, total)``（可选）用于**后台烘焙**报进度；返回 ``False``
表示用户取消，这时本函数返回 ``None``（整步作废，绝不交付半张图）。
预览调用不传它（前端只要快）。

``grow=False``：画布尺寸不变——先把**原区域**填"空色"（内容被搬走了；
源图有真透明就填透明、否则填白，见 :func:`_empty_fill`），再把变换后的
选区内容画到它该在的位置。

``grow=True``：**不截**超出的部分——新画布 = 「变换后内容的完整外框」
（见 :func:`transform_region`）。返回 ``(QImage, (ox, oy))``，
``(ox, oy)`` = 新画布左上角在原坐标系里的位置。

这套几何是画布预览的**同一份**：``_ensure_transform_preview`` 直接调它
拿底图，所以"松手之后图变成什么样"在按下拖动的第一帧就已经定死了。

#### `transform_region(image: QImage, rect: QRectF, xf: QTransform)`

``grow`` 模式的目标画布：``(ox, oy, width, height)``。

用户口径（2026-10-02）：「一切以新图为准，新图什么样就什么样，老图不要了」
——最终图 = **变换后内容的完整外框**，而不是"原图 ∪ 变换后"。

内容 = ①变换后的选区（仿射把矩形映成平行四边形，落在四角外接框内）
∪ ②**选区之外**原本就留着的那部分原图（选区整体移走时这块为空）。
选区原位被移走、内容被填白，所以**不再算进外框**——若按"原图边界"取并，
整体平移就会凭空多出一条填白边（用户要的正是把它去掉）。

#### `draw_text(image: QImage, pos: QPointF, text: str, px: int, color: QColor, family: str | None=None) -> QImage`

在 ``pos``（文字块左上角）画文字（可多行，行距 1.25 倍）；空文本原样返回。

``family`` 缺省用主题字体；文字块（就地编辑）烧进图片时传块当时的
family，保证"所见即所得"。

---

## `desktop.components.viewers.image_editor.text_item`

源码：[`desktop/components/viewers/image_editor/text_item.py`](../../desktop/components/viewers/image_editor/text_item.py)

画布上的**就地编辑文字块**（从 ``image_editor.py`` 拆出）。

``TextBlockItem`` 只依赖画布的少量回调（``_move_text_outline`` /
``_hide_text_outline`` / ``_active_text_block``），刻意不 import 画布，
避免循环依赖。

### `class TextBlockItem(QGraphicsTextItem)`

画布上的待插入文字块：就地编辑（光标可见），按住拖动整体移动。

交互口径：**单击**进编辑态放光标（QGraphicsTextItem 原生），**按住
拖动**超过阈值 = 移动整块。刻意不复用 ``ItemIsMovable``——它与文本
编辑的"按住选字"打架，这里按位移阈值自己分流。拖动全程由画布的
**边界虚线框**跟随（悬停即显示、松手即消失），用户随时知道"这一块
会被整体挪走"（用户 2026-10-01：手机作图式文字）。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(pos: QPointF, px: int, color: QColor, family: str)` | — |
| `apply_style(family: str, px: int, color: QColor) -> None` | 选项行改字体/字号/颜色时对块即时生效（编辑中也能改）。 |
| `mousePressEvent(event) -> None` | Qt 事件覆写：按下（选中 / 开始拖拽或绘制）。 |
| `mouseMoveEvent(event) -> None` | Qt 事件覆写：移动（拖拽 / 缩放中的实时更新）。 |
| `mouseReleaseEvent(event) -> None` | Qt 事件覆写：松开（提交本次编辑）。 |
| `keyPressEvent(event) -> None` | Qt 事件覆写：键盘操作（如 Delete 删除选中项）。 |
| `focusInEvent(event) -> None` | — |
| `focusOutEvent(event) -> None` | — |

##### `apply_style(family: str, px: int, color: QColor) -> None`

选项行改字体/字号/颜色时对块即时生效（编辑中也能改）。

⚠️ 是**整块**生效：setFont/setDefaultTextColor 作用于整个文档，
与手机作图App一致——样式是段落属性，不做逐字混排。

---

## `desktop.components.viewers.image_view.core`

源码：[`desktop/components/viewers/image_view/core.py`](../../desktop/components/viewers/image_view/core.py)

框编辑画布 ``ImageView``：**装配点 + 基座**。

从 ``image_view.py`` 拆出（2026-10-07）。本文件放类头（信号/类属性）、
``__init__``、装图/取图、选中与框数据访问；绘制在 ``render``，编辑交互在
``edit``（Mixin）。方法体逐字未改。

### `class ImageView(RenderMixin, EditMixin, ZoomMixin, QLabel)`

大图查看：随控件尺寸实时缩放，支持在图片坐标系叠加切割框。

``zoomable=True`` 时提供预览缩放/平移（滚轮缩放、右上角操作条、放大后
左键拖动平移）；检测版框（框可编辑）画布不启用。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(placeholder: str='无预览', parent=None, *, zoomable: bool=False)` | 初始化画布与框编辑状态；placeholder 为空图时的占位文案。 |
| `has_image() -> bool` | 当前是否已装入图片。 |
| `full_mode() -> bool` | 本页是否为整幅(fullcontent)——整幅页只有「整幅」一种框类型。 |
| `max_boxes() -> int` | 本页允许的框数上限：整幅 1 个；半幅左右各一，共 2 个。 |
| `selected_index() -> int` | 当前选中的框下标；无选中为 -1。 |
| `select_box(index: int) -> None` | 程序化选中第 index 个框（-1 = 取消选中）并重绘。 |
| `box_kinds() -> list` | 当前每个框的类型：``"left"`` / ``"right"`` / ``"full"`` / ``"half"``。 |
| `set_side_override(side: str \| None, rerender: bool=True) -> None` | 告知「用户在半幅页上指定的左右」（``"left"``/``"right"``/``None``）。 |
| `side_override() -> str \| None` | 当前页的用户指定左右（无指定为 ``None``）。 |
| `set_single_column(single_column: bool, rerender: bool=True) -> None` | 告知「整本书已判定为单栏书」（``utils.book_layout.profile_book``）。 |
| `single_column() -> bool` | 当前是否按**单栏书**显示（宿主据此算标签，见 ``box_names``）。 |
| `set_boxes_editable(editable: bool) -> None` | 开关框编辑；开启时接受点击焦点以响应键盘删除。 |
| `set_edge_dashed(enabled: bool) -> None` | 图片边缘是否画一圈虚线（去底色页用：透明底成品要能看出边界）。 |
| `set_reference_boxes(boxes: list) -> None` | 设置参考框（橙色虚线，不参与编辑）并重绘。 |
| `set_image(image, boxes=None, image_size: QSize \| None=None) -> None` | 装入图片并重置编辑状态。 |
| `set_boxes(boxes: list, image_size: QSize, full: bool=False, selected: int \| None=None) -> None` | 仅更新切割框、形态与图片原始尺寸并重绘（不换图）。 |
| `clear_image(text: str='无预览') -> None` | 清空图片与全部框（含参考框），显示占位文案。 |
| `preview_edge() -> int` | 当前控件需要多高的预览分辨率（**最长边**像素数）。 |

##### `__init__(placeholder: str='无预览', parent=None, *, zoomable: bool=False)`

初始化画布与框编辑状态；placeholder 为空图时的占位文案。

``zoomable``：是否启用预览缩放/平移（默认关；检测版框等可编辑画布
保持原样不启用）。

##### `box_kinds() -> list`

当前每个框的类型：``"left"`` / ``"right"`` / ``"full"`` / ``"half"``。

与 :meth:`_draw_boxes` 用的是**同一份规则**（整幅页恒为 full；单栏书里
一个横跨整页的框是 half；其余半幅页按中心位置判左右），所以面板高亮
与实际画出的标签永远一致。

##### `set_side_override(side: str | None, rerender: bool=True) -> None`

告知「用户在半幅页上指定的左右」（``"left"``/``"right"``/``None``）。

⚠️ 这是**用户声明**，不是按位置算的左右：半幅的框横跨整页、中心压在
中线上，位置判定没有意义（用户 2026-10-17）。为真时标签与面板高亮都
显示该侧；``None`` 退回按整本书自动判定的「半幅」。

``rerender=False`` 同 :meth:`set_single_column`：后面紧跟 ``apply_boxes``
时别画两遍。

##### `set_single_column(single_column: bool, rerender: bool=True) -> None`

告知「整本书已判定为单栏书」（``utils.book_layout.profile_book``）。

⚠️ 仅记录全书结论：本页「半幅」标注已是**页级判据**（用户 2026-10-23，
任务 0004），单个宽框在任何书里都标「半幅」。保留本方法是为了让宿主
不必区分新旧行为。

``rerender=False``：调用方紧接着还会 ``apply_boxes``（那本身就会重绘），
两次重绘是白花——宿主一次切换类型不该画两遍（用户报的卡顿）。

##### `set_edge_dashed(enabled: bool) -> None`

图片边缘是否画一圈虚线（去底色页用：透明底成品要能看出边界）。

用户 2026-10-23：「去底色页面，图片边缘要画虚线」——白底转透明后，
页面与画布底色接近，不勾边就像图片消失了一截。

##### `set_image(image, boxes=None, image_size: QSize | None=None) -> None`

装入图片并重置编辑状态。

image 为 QImage；image_size 非空时作为框坐标的坐标系基准（大图可能被
降采样显示，坐标必须按原始尺寸算）。

##### `set_boxes(boxes: list, image_size: QSize, full: bool=False, selected: int | None=None) -> None`

仅更新切割框、形态与图片原始尺寸并重绘（不换图）。

boxes 为图片像素坐标；image_size 为坐标映射基准，与显示缩放无关。
``full=True`` 表示本页是整幅(fullcontent)：框显示为「整幅」且**只允许
一个**；否则是半幅页，框按中心位置显示为左/右，最多两个。
``selected`` 非负时把选中态落到该下标（宿主切换框类型后保持选中）。

⚠️ 名称/颜色不在这里传：它们由 `box_styles` 按**中心位置**每帧现算，
这样拖动框跨过中线时名字与颜色会立刻跟着换（用户 2026-09-29 要求）。

##### `clear_image(text: str='无预览') -> None`

清空图片与全部框（含参考框），显示占位文案。

⚠️ ``_scaled_base`` 必须一起丢：它是按 ``_pixmap_version`` 缓存的那张
SmoothTransformation 底图（3000px 源图缩到画布约 37MB）。只清
``_pixmap`` 的话，离开步骤后这张降采样图仍被这个缓存攥着，等于
"以为释放了、其实没释放"（离屏自测里也看不出来：内存涨在 QPixmap
里的隐式共享上）。

##### `preview_edge() -> int`

当前控件需要多高的预览分辨率（**最长边**像素数）。

按控件的**物理**像素算（逻辑尺寸 × dpr），取宽高较大者：图片按等比
缩放适配控件，长边必定落在控件的长边上，所以按较大边给就够。

交给 ``PreviewWorker(longest_edge=...)`` 用。⚠️ 早先四处调用点都写死
1600：高分屏（150%~200%）或大窗口下屏幕需要的像素比 1600 还多，
源图只能被放大 → 糊。实测（.workbuddy/perf/2026-09-24-preview-sharpness.md）
把密度拉满后 RMSE 再降 30~50%、锐度再涨 1.4~1.7 倍，代价是每页多 25~160ms。

---

## `desktop.components.viewers.image_view.edit`

源码：[`desktop/components/viewers/image_view/edit.py`](../../desktop/components/viewers/image_view/edit.py)

``ImageView`` Mixin：**鼠标/键盘编辑**。

框的选中/拖拽/四角缩放/双击/右键/键盘删除。（从 ``image_view.py`` 拆出，2026-10-07；方法体逐字未改）。

### 模块常量

| 名称 | 值 |
| --- | --- |
| _NEW_BOX_MIN_DRAG_PX | `3` |
| AUTOPAN_EDGE_PX | `32` |
| AUTOPAN_INTERVAL_MS | `16` |
| AUTOPAN_MIN_STEP | `3.0` |
| AUTOPAN_MAX_STEP | `18.0` |

### `class EditMixin(ImageViewHost)`

框的选中/拖拽/四角缩放/双击/右键/键盘删除。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `mousePressEvent(event) -> None` | Qt 事件覆写：按下（选中 / 开始拖拽或绘制）。 |
| `mouseMoveEvent(event) -> None` | Qt 事件覆写：移动（拖拽 / 缩放中的实时更新）。 |
| `mouseReleaseEvent(event) -> None` | Qt 事件覆写：松开（提交本次编辑）。 |
| `mouseDoubleClickEvent(event) -> None` | 双击 → ``double_clicked``（宿主打开图片预览弹窗）。 |
| `contextMenuEvent(event) -> None` | 右键大图 → ``context_menu_requested``（宿主弹「查看 / 编辑」菜单）。 |
| `keyPressEvent(event) -> None` | Qt 事件覆写：键盘操作（如 Delete 删除选中项）。 |
| `keyReleaseEvent(event) -> None` | 松开空格：退出临时手形；正在拖的平移继续到鼠标松开为止。 |
| `focusOutEvent(event) -> None` | 失焦时清掉空格手形/进行中的平移/自动平移，避免状态粘住。 |

##### `mouseDoubleClickEvent(event) -> None`

双击 → ``double_clicked``（宿主打开图片预览弹窗）。

⚠️ 必须把本次按下可能已经开始的"手绘新框"清干净：双击的第一下会先落到
``mousePressEvent`` 的"空白处 → 手绘"分支，不清就会在图上留一个跟着
鼠标跑的橡皮筋残影，而且第二下松开还会真的落一个框。

##### `contextMenuEvent(event) -> None`

右键大图 → ``context_menu_requested``（宿主弹「查看 / 编辑」菜单）。

没有图时不弹（没有可查看/可编辑的东西），交给默认处理。框编辑用的是
左键（见 mousePressEvent），右键不参与，两者不打架。

---

## `desktop.components.viewers.image_view.render`

源码：[`desktop/components/viewers/image_view/render.py`](../../desktop/components/viewers/image_view/render.py)

``ImageView`` Mixin：**绘制与坐标映射**。

重绘整张预览（框/参考框/整幅虚框）与图↔屏坐标映射。（从 ``image_view.py`` 拆出，2026-10-07；方法体逐字未改）。

### `class RenderMixin(ImageViewHost)`

重绘整张预览（框/参考框/整幅虚框）与图↔屏坐标映射。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `resizeEvent(event) -> None` | Qt 事件覆写：尺寸变化时重算布局 / 重新缩放。 |
| `event(event) -> bool` | 跨显示器拖动（dpr 变化）时按新 dpr 重画。 |

##### `event(event) -> bool`

跨显示器拖动（dpr 变化）时按新 dpr 重画。

Qt 在窗口 dpr 变化时发 ``DevicePixelRatioChange``，**不保证**同时发
``resizeEvent``。不接这个事件的话，把窗口从 100% 屏拖到 200% 屏，
图会一直停在按旧 dpr 出的那版（明显发糊），要等下次换页才恢复。

---

## `desktop.components.viewers.image_view.styles`

源码：[`desktop/components/viewers/image_view/styles.py`](../../desktop/components/viewers/image_view/styles.py)

框的配色/名称与绘制样式（**纯数据 + 纯函数**，无 Qt 部件依赖）。

从 ``image_view.py`` 拆出（2026-10-07）。其它模块（检测框/去底色/打印预览）
可直接复用这里的框配色口径，不必依赖画布控件。

### 模块常量

| 名称 | 值 |
| --- | --- |
| HANDLE_RADIUS | `5` |

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `is_half_page(boxes, image_size, full: bool=False, single_column: bool=False) -> bool` | 本页是否该标成「半幅」（一个横跨整页的框）。 |
| `box_styles(boxes, image_size=None, full: bool=False, single_column: bool=False, side_override: str \| None=None)` | 框列表 → ``(names, colors)``，与 ``boxes``（去掉空项后）等长。 |
| `box_names(boxes, image_size=None, full: bool=False, single_column: bool=False, side_override: str \| None=None) -> list` | 框名称列表（大图信息条文案用）——与 :func:`box_styles` 同一份规则。 |

#### `is_half_page(boxes, image_size, full: bool=False, single_column: bool=False) -> bool`

本页是否该标成「半幅」（一个横跨整页的框）。

两条同时成立：非整幅页、**恰好一个框**、该框宽 ≥60% 页宽
（:func:`utils.book_layout.is_single_wide_box`——阈值只有那一处）。

⚠️ 用户 2026-10-23（任务 0004）：一页只检出一个 ``harfcontent``、框宽
>60% 时，中心位置**没有鉴别力**——它不可能与另一栏并排，必然是「半幅」。
所以这里是**页级判据**，不再像 2026-10-17 那样依赖 ``single_column``
（整本书是否单栏书）了：混合书里单个宽框页同样得认成半幅，不能按中心
硬拆左框/右框。``single_column`` 形参仅保留以兼容旧调用方，**不再参与判定**。

页宽未知（``None``/0）时返回 ``False``：没证据不下结论，宁可标成左/右框。

#### `box_styles(boxes, image_size=None, full: bool=False, single_column: bool=False, side_override: str | None=None)`

框列表 → ``(names, colors)``，与 ``boxes``（去掉空项后）等长。

- ``full=True``（整幅页 / fullcontent）：每个框都是「整幅」+ 靛蓝；
- ``side_override``（``"left"``/``"right"``）：**用户在「半幅」页上指定的
  左右**（存 ``boxes.json`` 的 ``side``）——优先于一切自动判定，直接标
  左框/右框。这种页的框横跨整页、中心压在中线上，按位置算出来的左右
  没有意义（用户 2026-10-17）；
- 本页只有一个横跨整页的框：标「半幅」+ 青（见 :func:`is_half_page`）
  ——它不可能有并排的另一栏，**不要求整本书是单栏书**（用户 2026-10-23，
  任务 0004）；
- 否则是半幅页：按**中心位置**判左右（`utils.box_geometry.half_sides`）。

⚠️ 优先级：``full`` > ``side_override`` > ``半幅``。整幅是 1 槽形态，
与半幅互斥；用户指定的左右则是对「半幅」的**明确否定**（他说这页其实
是某一边），所以要先于半幅判定。

⚠️ 这里以前按"框的序号/个数"命名（1 个框→「整幅」、2 个→「左/右」），于是
删掉一个框会让剩下的框"变身"（用户 2026-09-29 报）。现在类型只由上述
四条决定，**与有几个框无关**。

---

## `desktop.components.viewers.image_view.zoom`

源码：[`desktop/components/viewers/image_view/zoom.py`](../../desktop/components/viewers/image_view/zoom.py)

``ImageView`` Mixin：**预览缩放/平移**与右上角缩放操作条。

设计口径
========
- **百分比以「适应窗口」为 100%**：各步骤中间预览的来源不同（PDF 矢量页、
  去底色透明 PNG、打印合成图……），不存在统一的「原始像素」基准，倍率只
  表达"相对适应窗口的显示大小"。双击大图打开的预览弹窗仍按原图像素给 100%。
- **只给只读预览启用**（``ImageView(..., zoomable=True)``）。检测版框画布左键
  已被画框/移框/缩放手柄占满，本轮不启用（``zoomable=False``）。
- **缩放/平移只改视图，不改图也不改框坐标**：坐标映射仍统一走
  ``_scale_x/_scale_y/_offset_x/_offset_y``，``_to_image_coords``、命中判断、
  画框全部自动跟着走；叠加层的绘制原点由 ``_draw_origin_x/_draw_origin_y``
  给出（适应路径＝位图内局部坐标 0；放大路径＝控件里图片左上角）。
- **检测版框也可缩放**（2026-12-28）：左键三段语义（手柄/框内/空白画框）一字
  不动，平移改用**中键拖动**或**空格 + 左键拖动**；可编辑态的空白左键仍是画新框。
- 适应状态（``_zoom == 1`` 且无平移）仍走 ``RenderMixin._rerender`` 原来的
  整图缩放路径——常规查看像素级不变；放大后才走「把可见部分合成到视口大小
  位图」的路径，内存不随倍率膨胀。

### 模块常量

| 名称 | 值 |
| --- | --- |
| MIN_ZOOM | `1.0` |
| MAX_ZOOM | `4.0` |
| WHEEL_ZOOM_STEP | `1.15` |
| ZOOM_BAR_MARGIN | `10` |
| PAN_KEEP_VISIBLE_PX | `48` |

### `class ZoomBar(QWidget)`

浮在预览区右上角的缩放操作条：缩小 / 百分比 / 放大 / 适应窗口。

只在有图且启用缩放时显示；自绘半透明白底圆角药丸（不引样式表），按钮
用 qfluentwidgets 的透明按钮（与提示条 ``HintBanner`` 的关闭钮同一路）。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(parent: QWidget \| None=None) -> None` | — |
| `paintEvent(event) -> None` | 自绘半透明白底圆角药丸 + 细描边（压在图上也要读得清）。 |

### `class ZoomMixin(ImageViewHost)`

缩放状态、右上角操作条、滚轮缩放与拖动画布平移。

平移是**拖动视图**（不改图片/框坐标）：**任何倍率（含 100%）**在预览区任意
位置都能起拖——图片内、图片外空白处同等对待，内容跟手移动；图片边缘可被
拖出窗口外（只保留至少 ``PAN_KEEP_VISIBLE_PX`` 可见以防拖丢）。
- 只读预览：左键或中键拖动即可平移；
- 检测版框（可编辑框）：左键语义保留给手柄/框/画新框，平移用**中键拖动**、
  **空格 + 左键拖动**（空格手形）或**图片外空白处左键拖动**。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `zoom() -> float` | 当前缩放倍率（1.0 = 适应窗口 = 100%）。 |
| `set_zoom_enabled(enabled: bool) -> None` | 运行期开关缩放能力；关闭时回到适应窗口并隐藏操作条。 |
| `zoom_in() -> None` | 放大到下一档（无法再大时停在最大值）。 |
| `zoom_out() -> None` | 缩小到上一档（最小停在适应窗口）。 |
| `reset_zoom() -> None` | 回到适应窗口（100%，取消平移）。 |
| `wheelEvent(event) -> None` | 滚轮缩放：以**光标下的那一点**为锚点；未启用缩放时交回默认。 |

---

## `desktop.components.viewers.image_viewer.boxes`

源码：[`desktop/components/viewers/image_viewer/boxes.py`](../../desktop/components/viewers/image_viewer/boxes.py)

``ImageViewerWidget`` Mixin：**框数据接口**。

把检测框交给画布、选中与整幅模式查询。（从 ``image_viewer.py`` 拆出，2026-10-07；方法体逐字未改）。

### `class BoxesMixin(ImageViewerHost)`

把检测框交给画布、选中与整幅模式查询。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `apply_boxes(boxes: list[tuple], image_size: QSize, info_text: str='', full: bool=False, selected: int=-1) -> None` | 在当前大图上叠加切割框（图片像素坐标）；大图未就绪时挂起等待。 |
| `set_single_column(single_column: bool) -> None` | 告知画布「整本书是单栏书」：横跨整页的半幅框标「半幅」而非左/右框。 |
| `set_side_override(side: str \| None, rerender: bool=True) -> None` | 告知画布「用户在这个半幅页上指定了左/右」（``None``＝清除指定）。 |
| `side_override() -> str \| None` | 当前页的用户指定左右（无指定为 ``None``）。 |
| `single_column() -> bool` | 当前是否按单栏书显示（宿主算标签文案时与画面保持同一口径）。 |
| `set_reference_boxes(boxes: list) -> None` | 设置参考框（最终裁剪大框，虚线显示，不参与编辑）。 |
| `select_box(index: int) -> None` | 程序化选中第 index 个框（-1 = 取消选中）。 |
| `selected_index() -> int` | 当前选中的框下标；无选中为 -1。 |
| `box_full_mode() -> bool` | 本页是否为整幅(fullcontent)。 |
| `box_kinds() -> list` | 当前每个框的类型（"left"/"right"/"full"）。 |

##### `apply_boxes(boxes: list[tuple], image_size: QSize, info_text: str='', full: bool=False, selected: int=-1) -> None`

在当前大图上叠加切割框（图片像素坐标）；大图未就绪时挂起等待。

``full=True`` 表示本页是整幅(fullcontent)：框显示为「整幅」且只允许一个；
否则按框的**中心位置**显示为左/右框。名称/颜色由控件每帧现算，不用传。
``selected`` 为要选中的框下标（-1 = 不选），用于切换类型后保持选中。

##### `set_single_column(single_column: bool) -> None`

告知画布「整本书是单栏书」：横跨整页的半幅框标「半幅」而非左/右框。

⚠️ 结论来自整本书的统计（``utils.book_layout.profile_book``），由宿主
算好后传入。这里只转发，判据不在本层重写。

##### `set_side_override(side: str | None, rerender: bool=True) -> None`

告知画布「用户在这个半幅页上指定了左/右」（``None``＝清除指定）。

半幅的框横跨整页、中心压在中线上，按位置判左右没有意义，所以由用户
指定（用户 2026-10-17）。指定值存在 boxes.json 的 ``side``。
``rerender=False``＝调用方随后还会 ``apply_boxes``，别画两遍。

---

## `desktop.components.viewers.image_viewer.core`

源码：[`desktop/components/viewers/image_viewer/core.py`](../../desktop/components/viewers/image_viewer/core.py)

``ImageViewerWidget``：**装配点 + 基座 + 展示主路径**。

从 ``image_viewer.py`` 拆出（2026-10-07），2026-11-22 又按职责把「清单装填 /
缩略图 / 选页加载」拆到 ``listing.py``（ListingMixin）、把「大图上屏 / 刷新 /
尺寸文案」拆到 ``display.py``（DisplayMixin）。本文件放类头（信号/类属性）、
``__init__``、宿主协议（``_zoom_*``）与少量与清单无关的开关。方法体逐字未改。

⚠️ 宿主协议三个方法留在本类，才能盖住 ``ZoomPopupMixin`` 的默认实现。

### `class ImageViewerWidget(ThumbsCacheMixin, PdfSourceMixin, BoxesMixin, ListingMixin, DisplayMixin, QWidget, ThumbsMixin, ZoomPopupMixin)`

图片查看器：缩略图条 + 大图，支持切割框叠加、拖动与页面增删按钮。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(editable: bool=False, show_boxes: bool=False, empty_hint: str='暂无图片', image_size_provider=None, thumb_provider=None, image_editable: bool=True, parent=None, page_labels: bool=False)` | 构建左侧缩略图条与右侧大图；editable 时追加删除/插入按钮。 |
| `paths() -> list[Path \| str]` | 当前页面清单（按显示顺序）。 |
| `current_path() -> Path \| None` | 当前选中的页面路径；无选中或无清单时为 None。 |
| `navigate(forward: bool) -> None` | 方向键翻页（详情页 ←/→ 调用；联动预览刷新，见 ThumbStrip.navigate）。 |
| `set_insert_visible(visible: bool) -> None` | 「＋/📁」两个**图片输入入口**的显隐（宿主按流程入口决定）。 |
| `set_empty_hint(hint: str) -> None` | 换空态文案（输入入口藏起来后，"请点下方「＋」"就指错方向了）。 |
| `set_hint_banner(text: str) -> None` | 换画布顶部那条**红框提示**（空串＝收起）。 |

##### `__init__(editable: bool=False, show_boxes: bool=False, empty_hint: str='暂无图片', image_size_provider=None, thumb_provider=None, image_editable: bool=True, parent=None, page_labels: bool=False)`

构建左侧缩略图条与右侧大图；editable 时追加删除/插入按钮。

image_size_provider 供大图降采样时还原原始像素尺寸；thumb_provider
让缩略图条改用预生成小图，避免反复解码原图。
page_labels 为 True 时，缩略图标签显示列表页码而非文件名。

⚠️ ``editable`` 与 ``image_editable`` 是**两件事**：前者管**页面清单**
（增删/插入按钮，提取页等只读宿主传 False），后者管**图片内容**
（右键「编辑图片」+ 预览弹窗「编辑」按钮，2026-10-09 新增接口；
去底色阶段的 ``RembgPreviewWidget`` 传 False，只许预览）。

##### `paths() -> list[Path | str]`

装饰器：`property`

当前页面清单（按显示顺序）。

⚠️ 元素是 ``Path | str``（与 :meth:`set_images` 的入参一致）：调用方
两种都传，要拿名字/后缀时用 ``Path(x)`` 收一下。

##### `current_path() -> Path | None`

当前选中的页面路径；无选中或无清单时为 None。

返回 ``Path``：清单元素可能是 str，这里统一成 Path 交出去，调用方
就直接 ``.name`` / ``.stem`` 了。

##### `set_insert_visible(visible: bool) -> None`

「＋/📁」两个**图片输入入口**的显隐（宿主按流程入口决定）。

⚠️ 只动这两个，**不碰**🗑：删图是清单管理，不是"喂图片"的入口，
在哪一步都该有（详情页把它留在原地，见构造处的红框注释）。
``editable=False`` 的查看器没有这两个按钮，静默忽略。

##### `set_empty_hint(hint: str) -> None`

换空态文案（输入入口藏起来后，"请点下方「＋」"就指错方向了）。

当前正空着的话立刻把两处占位（缩略图条 + 大图）一起换掉；有图时
只存着，等下次清空自然用新文案。⚠️ 占位要**清了重加**：
``add_placeholder`` 是追加语义，直接再调会叠出两条占位条目。

##### `set_hint_banner(text: str) -> None`

换画布顶部那条**红框提示**（空串＝收起）。

只有「检测版框」用它（用户 2026-11-12：提示用户可以在图上手动调整
框类型与手绘框）。文案由业务层现算（``box_kinds.manual_hint_text``），
控件只负责显示；用户点过 × 之后这里怎么调都不会再弹（见 HintBanner）。

---

## `desktop.components.viewers.image_viewer.display`

源码：[`desktop/components/viewers/image_viewer/display.py`](../../desktop/components/viewers/image_viewer/display.py)

``ImageViewerWidget`` 的**大图展示**（DisplayMixin）：上屏、刷新与尺寸文案。

### `class DisplayMixin(ImageViewerHost)`

当前页大图的上屏、重载与信息条。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `set_preview_spec_provider(provider) -> None` | 设置「大图按参数合成」的提供者（``None`` = 关掉，显示原图）。 |
| `refresh_current() -> None` | 按**最新参数**重载当前页大图（清单、缩略图条、当前行都不动）。 |
| `apply_edited_image(path_text: str, image) -> None` | 编辑结果**立即上屏**（不等文件重解码/缩略图重生成）。 |
| `refresh_page(path_text: str) -> None` | 某页缩略图缓存重生成后刷新条目图标（大图由 apply_edited_image |
| `reload_thumb(path_text: str) -> None` | 某张图的**文件内容**被覆盖后：忘掉旧缓存记忆并按新文件重取缩略图。 |

##### `set_preview_spec_provider(provider) -> None`

设置「大图按参数合成」的提供者（``None`` = 关掉，显示原图）。

``provider(path_text, index, total) -> dict | None``：返回的字典原样交给
``PreviewWorker(print_spec=...)``（几何规则见 ``utils.page_layout``），
并可带一个 ``note`` 键——它会顶替大图下方那行"原始像素尺寸"文案。

用户 2026-11-21：独立功能页也要"改参数立刻看单张效果"。参数变化后的
重载走 :meth:`refresh_current`，两者配合就是实时预览。

⚠️ **只影响大图**：缩略图条仍按真实文件解码——把排版效果套到缩略图上
会让每一条都变成一整张纸（全白、看不清内容，还慢）。

##### `refresh_current() -> None`

按**最新参数**重载当前页大图（清单、缩略图条、当前行都不动）。

PDF 页模式（提取页未提取时的形态）直接返回：那里没有"按参数重合成"
的语义，页内容由 PDF 本身决定。

##### `apply_edited_image(path_text: str, image) -> None`

编辑结果**立即上屏**（不等文件重解码/缩略图重生成）。

编辑弹窗确认后由宿主调用：当前页大图直接换成编辑结果，条目图标
用编辑结果现缩一张，缩略图缓存随后由宿主后台重生兜底。清单里没有
这个路径（或图无效）时是空操作。

##### `refresh_page(path_text: str) -> None`

某页缩略图缓存重生成后刷新条目图标（大图由 apply_edited_image
即时同步过，不再重载）。路径不在清单里时是空操作。

##### `reload_thumb(path_text: str) -> None`

某张图的**文件内容**被覆盖后：忘掉旧缓存记忆并按新文件重取缩略图。

⚠️ 必须真的"忘掉"（:attr:`_thumb_cache_ready` 里那条）：缓存文件名带
**大小**（``book_key`` 含 size），编辑器改了像素尺寸就换了文件名，
而记忆里那条旧路径仍指向**覆盖前**的缓存文件——只刷不丢会一直显示
编辑前的样子（用户报「独立步骤里编辑不生效」就是这么来的）。

---

## `desktop.components.viewers.image_viewer.listing`

源码：[`desktop/components/viewers/image_viewer/listing.py`](../../desktop/components/viewers/image_viewer/listing.py)

``ImageViewerWidget`` 的**清单装填 / 缩略图 / 选页加载**（ListingMixin）。

### `class ListingMixin(ImageViewerHost)`

页面清单、缩略图装填与当前页大图的加载编排。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `set_images(paths: list[Path \| str], boxes_map: dict \| None=None, force: bool=False) -> None` | 设置页面清单并重建缩略图条；清单未变则仅通知宿主重读。 |
| `release_buffers() -> None` | 离开本步骤：丢掉大图与整条缩略图位图（清单/当前行原地保留）。 |
| `restore_buffers() -> None` | 回来：重装条目图标 + 重载当前页大图（未被释放时是空操作）。 |

##### `set_images(paths: list[Path | str], boxes_map: dict | None=None, force: bool=False) -> None`

设置页面清单并重建缩略图条；清单未变则仅通知宿主重读。

``paths`` 元素可以是 ``Path`` **或** ``str``——统一在这里转成 ``Path``
再往下传。⚠️ 这不是顺手为之：内部 ``_select_image`` 把元素直接交给
:class:`~desktop.workers.PreviewWorker`，而那个 worker 在 ``run()`` 里
要读 ``self.path.suffix``；调用方传字符串的话，异常发生在**子线程
run() 内部**，只经 ``failed`` 信号回到预览区显示成
「加载失败：'str' object has no attribute 'suffix'」（用户 2026-10-03 报）。
在边界一次收干净，比让每个调用点各自记得 ``str(p)``→``p`` 可靠。

``boxes_map`` 预留（当前未用）。

``force``：清单**一模一样**时也把图标重新解码一遍（保留当前行与选中）。
⚠️ 为什么需要：这些页面图会被**同名覆盖**（单页重提取、编辑器回写），
路径清单看不出变化，而条目图标是**解码一次就存进 QIcon**的——不强制
重装就永远停在覆盖前那张。判据由宿主按"上游产物内容变了没有"给出
（``desktop.utils.files.dir_content_signature``），不是每次刷新都强制。

##### `release_buffers() -> None`

离开本步骤：丢掉大图与整条缩略图位图（清单/当前行原地保留）。

只释放**可重建的位图**：大图（含降采样底图）与条目图标都是几十 MB
级的解码结果，离开这一步就再也用不到；回来由 :meth:`restore_buffers`
按同一份清单重装（图标走 ``_load_thumbs`` 的缓存小图，不重新解码原图）。

⚠️ 不改 ``_paths`` / 不清 ``currentRow``：切回来要停在用户原来那页，
且 ``set_images`` 的增量/早退判据都靠这两样。

---

## `desktop.components.viewers.image_viewer.pdf`

源码：[`desktop/components/viewers/image_viewer/pdf.py`](../../desktop/components/viewers/image_viewer/pdf.py)

``ImageViewerWidget`` Mixin：**PDF 页源**。

把 PDF 页当图片源（懒渲染 + 缓存）。（从 ``image_viewer.py`` 拆出，2026-10-07；方法体逐字未改）。

### `class PdfSourceMixin(ImageViewerHost)`

把 PDF 页当图片源（懒渲染 + 缓存）。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `set_pdf_source(pdf: Path \| str, cache_dir: Path \| None=None, gen: int=0) -> None` | 源是一本 **PDF**：左栏显示它的页缩略图，右侧大图按需渲高清页。 |
| `begin_pdf_pages(count: int, path: str='') -> None` | PDF 页数已known：按「第 N 页」建缩略图条目并选中第一页。 |
| `set_pdf_thumb(gen: int, index: int, image) -> None` | PDF 第 index 页的缩略图就绪：填进缩略图条第 index 条。 |

##### `set_pdf_source(pdf: Path | str, cache_dir: Path | None=None, gen: int=0) -> None`

源是一本 **PDF**：左栏显示它的页缩略图，右侧大图按需渲高清页。

这是「图片提取」页未提取时的形态（用户 2026-10-03：「在未提取图片之前
是按照缩略图，单独图片显示」）——选完 PDF 就能翻页看，不必先跑一遍提取。

⚠️ 缩略图条显示的是 256px 缓存小图，但**右侧大图不是拿小图放大**：
点哪页就按需从 PDF 渲那一页（``_select_image`` 见 ``_page_source``），
所以放大事先看得清。缩略图由宿主用
:class:`~desktop.modules.thumb_source.ThumbSourceMixin` 起 pass 填充，
本方法只负责建条目（:meth:`begin_pdf_pages`）。

``gen`` 是代际号：换书时宿主递增，本控件据此丢弃旧书迟到的缩略图信号。

##### `begin_pdf_pages(count: int, path: str='') -> None`

PDF 页数已known：按「第 N 页」建缩略图条目并选中第一页。

⚠️ 与 ``PdfViewerWidget._metadata_ready`` 同一道护栏：后续轮次
（回扫/补缺页）页数没变时**不能清空重建**——那会把已经加载好的图标
全丢掉，只剩占位符。

##### `set_pdf_thumb(gen: int, index: int, image) -> None`

PDF 第 index 页的缩略图就绪：填进缩略图条第 index 条。

``gen`` 与 :meth:`set_pdf_source` 传的一致才算数——旧书那个还在跑的
worker 迟到时会被丢弃，否则**旧书的页会画进新书的缩略图条**。

---

## `desktop.components.viewers.image_viewer.thumbs`

源码：[`desktop/components/viewers/image_viewer/thumbs.py`](../../desktop/components/viewers/image_viewer/thumbs.py)

``ImageViewerWidget`` Mixin：**缩略图缓存**。

缩略图来源/缓存键/后台重渲。（从 ``image_viewer.py`` 拆出，2026-10-07；方法体逐字未改）。

### `class ThumbsCacheMixin(ImageViewerHost)`

缩略图来源/缓存键/后台重渲。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `set_thumb_source(paths: list[Path \| str], cache_dir: Path \| str, edge: int \| None=None, names: list[str \| None] \| None=None) -> None` | 清单是真实图片，但左侧缩略图走 ``cache_dir`` 下的**缓存小图**。 |

##### `set_thumb_source(paths: list[Path | str], cache_dir: Path | str, edge: int | None=None, names: list[str | None] | None=None) -> None`

清单是真实图片，但左侧缩略图走 ``cache_dir`` 下的**缓存小图**。

用户 2026-10-03：所有独立任务左侧都显示缩略图，且统一缓存在
``~/Documents/gujitools/singletask``。清单本身**仍然是真实图片路径**——
右侧大图、检测框按 ``Path(path).stem`` 取键、放大弹窗的编辑回写，
全都指着真实文件；缓存只喂缩略图条。

实现方式是**替换缩略图来源**而不是替换清单：``_thumb_provider`` 由
:meth:`set_thumb_source` 装上，:meth:`set_images` 的
``_load_thumbs`` 会自动走它（它本来就支持 ``thumb_provider``）。

``names``（可选，与 ``paths`` 等长）：每张图的**显式缓存文件名**。
extract 的缓存名是**序号**（``0001.jpg``）而非图键——同一页在
「未提取」阶段是 PDF 渲染、「提取后」是产物重渲，两次写**同一个文件**，
目标名只能由调用方给出（用户 2026-10-04「只保留一份、按序号处理」）。

---

## `desktop.components.viewers.image_zoom_dialog.canvas`

源码：[`desktop/components/viewers/image_zoom_dialog/canvas.py`](../../desktop/components/viewers/image_zoom_dialog/canvas.py)

预览画布：``ZoomTarget`` 与 ``ZoomableCanvas``。

从 ``image_zoom_dialog.py`` 拆出（2026-10-07）。方法体逐字未改。

### `class ZoomTarget`

弹窗某一页的数据来源（宿主在**主线程**里按页现造）。

``render`` 会在 **worker 线程**被调用，所以它只能读构造时快照下来的值
（路径、参数字典……），**不得**碰任何 QWidget——同 ``worker_thread_affinity``
的约束。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(render, note: str='', stem: str='', count: int=1, original=None, cap: int \| None=None, save_path=None, edit_path=None, locate_path=None, edit_label: str='编辑图片', show_text_tool: bool=True)` | render: ``(edge:int) -> worker``；cap: 渲染密度上限（如原图原生边长）。 |

##### `__init__(render, note: str='', stem: str='', count: int=1, original=None, cap: int | None=None, save_path=None, edit_path=None, locate_path=None, edit_label: str='编辑图片', show_text_tool: bool=True)`

render: ``(edge:int) -> worker``；cap: 渲染密度上限（如原图原生边长）。

``save_path``：本页显示的像素**就是**这个真实文件（Path | None）。
给了它，编辑器「完成」后把编辑结果覆盖回该文件（编辑器加载的也是
该文件的全分辨率原图，预览的降采样不掺和）；**只允许在"画布显示的
内容 1:1 就是这个文件"时给**——区域合成（effect）、打印重排、PDF
矢量页都是虚拟图，写回会把整张文件覆盖成一块裁剪区域，绝不能开。

``edit_path``：本页**编辑时要写回的真实文件**（Path | None），
可以不同于 ``save_path``——区域合成/打印效果这类派生显示，
显示的不是某个文件的全部像素，但它**派生自**一个真实文件；编辑
要改的是那个文件（各步骤改动因此串成一条链，最终落到 PDF）。
不传时回落 ``save_path``（1:1 显示的情形）。两者都为 None 表示
没有可回写的文件（PDF 矢量页等），右键菜单不提供「编辑图片」。

``edit_label``：右键菜单「编辑…」的文案，默认「编辑图片」。

``locate_path``：右键「定位图片资源」要定位的**真实文件**。不传时回落
``edit_path``（既有行为）。⚠️ 单独立一个字段是为了把"能定位"与"能编辑"
**解耦**：拼版「单张原图」按现行口径不给单图编辑（编辑统一作用于整页），
但它背后确实有文件，用户仍应该能定位到它（用户 2026-10-17：「检查每一步
图片需要定位」）。

``show_text_tool``：编辑器是否显示文字功能；默认显示。拼版页的图片
编辑可设为 ``False``，其余步骤不受影响。

### `class ZoomableCanvas(QGraphicsView)`

缩放画布：滚轮以光标为锚点缩放、左键拖拽平移、双击切换适应/100%。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(parent=None)` | 初始化场景、拖拽平移与锚点缩放（锚点由 QGraphicsView 原生支持）。 |
| `has_image() -> bool` | 当前是否已装入图片。 |
| `zoom() -> float` | 当前缩放倍率（1.0 = 100% = 1 图片像素对 1 设备像素）。 |
| `set_image(image: QImage \| None) -> None` | 装入图片并复位（适应窗口、清空翻转旋转）。 |
| `clear() -> None` | 卸载图片（关窗时释放大图内存）。 |
| `fit() -> None` | 适应窗口：整图完整可见（保持宽高比）。 |
| `set_zoom(zoom: float, anchor_pos: QPointF \| None=None) -> None` | 设置缩放倍率。 |
| `zoom_in() -> None` | 放大到下一档。 |
| `zoom_out() -> None` | 缩小到上一档。 |
| `image_rect() -> QRectF` | 图片在**场景坐标**里的实际占位（1 场景单位 = 1 图片像素）。 |
| `rotate_clockwise() -> None` | 顺时针旋转 90°。 |
| `rotate_counterclockwise() -> None` | 逆时针旋转 90°。 |
| `flip_horizontal() -> None` | 水平翻转（左右镜像）。 |
| `flip_vertical() -> None` | 垂直翻转（上下镜像）。 |
| `keyPressEvent(event) -> None` | ←/→ 翻页（工具条 tooltip 承诺过的快捷键，此前一直没实现）。 |
| `wheelEvent(event) -> None` | 滚轮缩放：以**光标下的那一点**为锚点（自己算，见 set_zoom）。 |
| `mouseDoubleClickEvent(event) -> None` | 双击在「100%」与「适应窗口」之间切换。 |
| `resizeEvent(event) -> None` | Qt 事件覆写：尺寸变化时重算布局 / 重新缩放。 |
| `orientation() -> QTransform` | 当前翻转/旋转矩阵（恒等 = 没动过朝向）。 |
| `export_image() -> QImage \| None` | 导出用图：已应用翻转/旋转的**整分辨率**图（缩放的屏幕比例不参与）。 |

##### `set_zoom(zoom: float, anchor_pos: QPointF | None=None) -> None`

设置缩放倍率。

``anchor_pos`` 是**视口坐标**下的不动点（滚轮传光标位置）；不传则以
视口中心为不动点。

⚠️ 刻意**不用** Qt 的 ``AnchorUnderMouse``：它依赖私有的
``lastMouseEventPosition``，弹窗刚打开就滚轮时那个值可能是陈旧的
（实测会退化成左上角），缩放会突然跳到一边。这里自己按"锚点处的场景
点在缩放前后保持不动"来算，结果只取决于传入的位置，既可预期也可测。

##### `image_rect() -> QRectF`

图片在**场景坐标**里的实际占位（1 场景单位 = 1 图片像素）。

⚠️ 与 ``sceneRect()`` 区分：场景矩形为了"没缩放也能拖"会被**居中扩展**
到至少视口那么大（见 :meth:`_sync_scene_rect`），所以几何/朝向判断一律
用本方法，只有滚动范围与 fitInView 的留白才看 ``sceneRect()``。

##### `keyPressEvent(event) -> None`

←/→ 翻页（工具条 tooltip 承诺过的快捷键，此前一直没实现）。

⚠️ 主动 ignore 掉：QGraphicsView 默认用方向键**滚动视图**，焦点落在
画布上时事件到不了对话框，翻页就死了；这里显式放行给父级。

##### `orientation() -> QTransform`

当前翻转/旋转矩阵（恒等 = 没动过朝向）。

编辑器回写原图时用它把朝向"烤"进全分辨率原图——见
``ImageZoomDialog._edit_image``。

---

## `desktop.components.viewers.image_zoom_dialog.consts`

源码：[`desktop/components/viewers/image_zoom_dialog/consts.py`](../../desktop/components/viewers/image_zoom_dialog/consts.py)

图片预览弹窗的**模块级常量**（缩放档位/渲染密度/尺寸等）。

从 ``image_zoom_dialog.py`` 拆出（2026-10-07）。

### 模块常量

| 名称 | 值 |
| --- | --- |
| WHEEL_STEP | `1.15` |
| RENDER_HEADROOM | `2.5` |
| MIN_RENDER_EDGE | `1600` |
| MAX_RENDER_EDGE | `4000` |
| JPEG_QUALITY | `95` |
| PAN_MARGIN_RATIO | `0.25` |
| OVERWRITE_JPEG_QUALITY | `95` |

---

## `desktop.components.viewers.image_zoom_dialog.dialog`

源码：[`desktop/components/viewers/image_zoom_dialog/dialog.py`](../../desktop/components/viewers/image_zoom_dialog/dialog.py)

图片预览弹窗 ``ImageZoomDialog``（工具栏/缩放/翻页/下载/编辑入口）。

从 ``image_zoom_dialog.py`` 拆出（2026-10-07）。方法体逐字未改。

### `class ImageZoomDialog(QDialog, WorkerHost)`

图片预览弹窗：拖拽平移、滚轮/按钮缩放、翻转旋转、下载、翻页。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(parent=None, factory=None, max_edge: int=MAX_RENDER_EDGE, editable: bool=True)` | ``factory(index) -> ZoomTarget \| None``，在**主线程**里现造该页来源。 |
| `set_editable(editable: bool) -> None` | 运行期改「是否可以编辑」：工具栏「编辑」按钮显隐随之同步。 |
| `show_for(factory=None, index: int=0) -> None` | 打开/翻到某一页。``factory(index) -> ZoomTarget \| None``（主线程现造）。 |
| `mouseDoubleClickEvent(event) -> None` | 双击**顶部工具栏**空白 → 全屏/还原。 |
| `eventFilter(obj, event) -> bool` | 点「百分比」标签 → 回 100%（标签兼做缩放复位的入口）。 |
| `keyPressEvent(event) -> None` | 快捷键：←/→ 翻页、+/- 缩放、0 适应窗口、1 原始比例、R 旋转。 |
| `closeEvent(event) -> None` | **X 按钮 / 窗口管理器**那条关窗路：清理后关窗。 |
| `reject() -> None` | Esc / 取消键：``QDialog`` 走的是这条，**不经过** ``closeEvent``。 |

##### `__init__(parent=None, factory=None, max_edge: int=MAX_RENDER_EDGE, editable: bool=True)`

``factory(index) -> ZoomTarget | None``，在**主线程**里现造该页来源。

``editable=False``：本弹窗**只许预览、不许编辑**——工具栏不给「编辑」
按钮（图片去底色阶段的预览，2026-10-09 用户）。

##### `set_editable(editable: bool) -> None`

运行期改「是否可以编辑」：工具栏「编辑」按钮显隐随之同步。

由宿主混入（``ZoomPopupMixin.set_image_editable``）在每次打开弹窗时
校准；直接改 ``edit_btn`` 显隐会绕过 :meth:`_edit_image` 的守卫，别那么做。

##### `mouseDoubleClickEvent(event) -> None`

双击**顶部工具栏**空白 → 全屏/还原。

⚠️ 系统标题栏的双击（最大化/还原）由 windowFlags 提供的 min/max
按钮接管；这里只管我们自己的工具栏行（用户 17:07 报「双击顶部栏
也可以全屏」「双击顶部栏，不是单击」）。画布的双击是 100%↔适应，
语义不同，互不干扰。

##### `keyPressEvent(event) -> None`

快捷键：←/→ 翻页、+/- 缩放、0 适应窗口、1 原始比例、R 旋转。

Esc 交给 QDialog 自己处理（关窗）。

##### `closeEvent(event) -> None`

**X 按钮 / 窗口管理器**那条关窗路：清理后关窗。

⚠️ 清理**不许阻塞等线程**：``thread.quit()`` 是排队回主线程执行的，
而 ``shutdown_workers`` 若在这一刻 ``wait``，主线程被占住 ⇒ quit 送不
进去，每个在飞线程都只能等满超时；大 PNG（羽化后是大量灰阶）渲染慢，
关窗时线程通常还在跑，连等几轮就是好几秒的假死。清理一律
**wait_ms=0**：只取消、不等待，线程摘出去自然跑完，结果因 token 置空
被丢弃（见 :meth:`_teardown`）。

⚠️ 关窗**不止这一条路**：``QDialog`` 的 Esc 走 ``reject()``，它
**根本不发 closeEvent**（实测：``QTest.keyClick(Esc)`` 后 closeEvent
调用次数 = 0，``canvas._image`` 仍攥着整图）。所以清理必须由
:meth:`_teardown` 统一承担、两条路都调，且**幂等**。

##### `reject() -> None`

Esc / 取消键：``QDialog`` 走的是这条，**不经过** ``closeEvent``。

为什么要接这里：Esc 是关预览最顺手的键，而它原本**一条清理都不做**——
大图不释放、渲染线程不 quit、token 不清（迟到的结果还会往隐藏画布上
装图）。这里把它接到同一套清理上（``close()`` 也会经由
``closeEvent`` 调到这里，:meth:`_teardown` 幂等所以不会重复做）。

---

## `desktop.components.viewers.image_zoom_dialog.icons`

源码：[`desktop/components/viewers/image_zoom_dialog/icons.py`](../../desktop/components/viewers/image_zoom_dialog/icons.py)

预览弹窗的**图标与朝向变换**（自绘翻转/旋转图标 + 显示矩阵）。

从 ``image_zoom_dialog.py`` 拆出（2026-10-07）。方法体逐字未改。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `display_transform(rotation: int=0, flip_h: bool=False, flip_v: bool=False) -> QTransform` | 翻转/旋转的变换矩阵——**屏幕与导出必须共用这一个**。 |
| `mirrored_rotate_icon() -> QIcon` | ``FIF.ROTATE`` 的水平镜像 = **逆时针（左旋）**。 |
| `flip_icon(horizontal: bool=True, color: QColor \| None=None) -> QIcon` | 翻转按钮的图标（水平/垂直 = 同一个图形转 90°）。 |

#### `display_transform(rotation: int=0, flip_h: bool=False, flip_v: bool=False) -> QTransform`

翻转/旋转的变换矩阵——**屏幕与导出必须共用这一个**。

⚠️ 屏幕侧走 ``QGraphicsPixmapItem.setTransform``、导出侧走
``QImage.transformed``。两处若各写一份，改一处就会出现「看到的和下载的
不一样」（翻转轴或旋转方向不一致）。

#### `mirrored_rotate_icon() -> QIcon`

``FIF.ROTATE`` 的水平镜像 = **逆时针（左旋）**。

qfluentwidgets 只提供一个旋转图标：ROTATE 的箭头在弧线底部**指向左**，
即顺时针（右旋）。左旋用它的镜像，两颗按钮的笔触天然一致、只差方向。

多档位 pixmap 是为了高分屏下不掉清晰度（图标源是 SVG，按需渲染）。

#### `flip_icon(horizontal: bool=True, color: QColor | None=None) -> QIcon`

翻转按钮的图标（水平/垂直 = 同一个图形转 90°）。

qfluentwidgets 没有可用的翻转图标：``SEARCH_MIRROR`` 是"带镜子的放大镜"，
语义不对；``SYNC`` 是循环箭头。自绘还有个好处——一对图标笔触完全一致，
且按需渲染，任意 dpr 下都锐利。

---

## `desktop.components.viewers.image_zoom_dialog.io`

源码：[`desktop/components/viewers/image_zoom_dialog/io.py`](../../desktop/components/viewers/image_zoom_dialog/io.py)

预览弹窗的**存盘原语**（下载另存 / 原子覆盖原图）。

从 ``image_zoom_dialog.py`` 拆出（2026-10-07）：两条写盘路径都收在这里，PNG
的"最省编码形态"也只在 ``utils.compact_png`` 一处实现——三个宿主（预览弹窗、
编辑器同步路、编辑器后台应用线程）共用同一份行为。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `save_image(image: QImage, path: str \| Path, quality: int=JPEG_QUALITY) -> bool` | 把 QImage 写到磁盘：``.jpg``/``.jpeg`` 走有损（quality），``.png`` 走 |
| `overwrite_image_file(image: QImage, target: Path, quality: int=OVERWRITE_JPEG_QUALITY) -> bool` | 把 ``image`` **原子**覆盖到 ``target``（格式按目标后缀）。 |
| `binary_ink(image: QImage)` | 这张图是**二值墨**稿 ⇒ 返回墨色 ``(r, g, b)``；否则 ``None``。 |
| `is_binary_image(image: QImage) -> bool` | 这张图是不是二值墨稿（``binary_ink`` 的布尔版本）。 |
| `harden_alpha_image(image: QImage, ink) -> QImage` | 把插值出来的灰边**压回"墨 + 透明"两种像素**，返回新 QImage（不改入参）。 |

#### `save_image(image: QImage, path: str | Path, quality: int=JPEG_QUALITY) -> bool`

把 QImage 写到磁盘：``.jpg``/``.jpeg`` 走有损（quality），``.png`` 走
紧凑编码，其余交给 Qt。

单独抽出来是为了可测——保存对话框在离屏环境里弹不出来。

⚠️ PNG 走 :func:`_save_png_compact`（**不是** ``image.save(path)``）：Qt
只会按 ``image.format()`` 原样落 8 位 RGBA/RGB，而"下载另存"出来的多半是
去底色那种二值/灰阶页——同样的像素，1 位调色板比 RGBA 小一个数量级
（实测 275KB → 141KB，见 ``utils.compact_png``）。逐像素无损。

#### `overwrite_image_file(image: QImage, target: Path, quality: int=OVERWRITE_JPEG_QUALITY) -> bool`

把 ``image`` **原子**覆盖到 ``target``（格式按目标后缀）。

⚠️ 必须走「临时文件 + os.replace」，不能就地写：任务目录里的页面图
可能是硬链接（workset 时代的遗产），就地写会把链接另一头的源文件一起
改掉；且覆盖途中被 200ms 一次的 extract 轮询/预览读到半截也是事故。
``os.replace`` 换的是目录项——读者要么看到完整旧图、要么看到完整新图，
旧 inode 原样留在硬链接另一头。

⚠️⚠️ **``quality`` 只对 JPEG 有意义，PNG 绝不能传**（2026-10-14 用户报障
「去底色图轻微编辑一下，实体图从 200K 涨到 5M」）：``quality`` 是 JPEG 的
画质，而 Qt 把 PNG 的 ``quality`` 当**反过来的压缩级别**用——传 95 等于
「压缩级别 ≈ 0」，PNG 几乎按原始字节存。用户机器上同一页的实测：

=============================  =========  ================================
写法                            体积       说明
=============================  =========  ================================
``save(png, "PNG", 95)``        7.59 MB    改前：与磁盘上那份坏文件逐字节同尺寸
``save(png, "PNG")``             130 KB    同一张图，只是不传 quality
:func:`_save_png_compact`         67 KB    1 位调色板（＝源文件的形态）
=============================  =========  ================================

所以 PNG 走 :func:`_save_png_compact`：既不传 quality，又按像素挑回
"1 位调色板 + tRNS"这类最省形态（规则与实测见 ``utils.compact_png``）。
其它格式沿用旧写法（BMP/TIFF 不认 quality，传了也无意义）。

#### `binary_ink(image: QImage)`

这张图是**二值墨**稿 ⇒ 返回墨色 ``(r, g, b)``；否则 ``None``。

规则本体在 :func:`utils.binary_ink.ink_color`（拼版侧
``services.imposition._looks_binary`` 判的是同一条 alpha 规则）。这里只做
QImage → 数组、以及"用过的 alpha 取值"那趟 ``bincount``。

⚠️ 判的必须是**烘焙源**（变换前那张），不是烘出来的结果——结果已经被插值
抹成灰边了，永远判否。

#### `harden_alpha_image(image: QImage, ink) -> QImage`

把插值出来的灰边**压回"墨 + 透明"两种像素**，返回新 QImage（不改入参）。

为什么要这一刀、以及为什么**必须连墨色一起归一**，见
:func:`utils.binary_ink.harden_alpha`（只压 alpha 会留下"灰色的墨"，
实测写回 594KB vs 归一后 85KB）。

``ink`` 必须来自**变换前**的源图（``binary_ink(image)`` 的返回值）——
变换后的结果里已经挑不出干净的墨色了。

---

## `desktop.components.viewers.image_zoom_dialog.popup`

源码：[`desktop/components/viewers/image_zoom_dialog/popup.py`](../../desktop/components/viewers/image_zoom_dialog/popup.py)

宿主侧混入 ``ZoomPopupMixin``：双击/右键开预览弹窗与「预览 / 编辑」菜单。

从 ``image_zoom_dialog.py`` 拆出（2026-10-07）。方法体逐字未改。

### `class ZoomPopupMixin`

宿主侧混入：双击/右键大图打开图片预览弹窗与「预览 / 编辑」菜单。

子类需要实现 :meth:`_zoom_target` 与 :meth:`_zoom_index`，并在
``__init__`` 里调 :meth:`_init_zoom_popup`。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `set_image_editable(editable: bool) -> None` | 运行期改「是否可以编辑图片」：菜单项与弹窗按钮随之同步。 |
| `close_zoom_popup() -> None` | 内容被换掉时关掉弹窗（弹窗里那页是打开时的快照，留着就是旧数据）。 |
| `edit_current_image() -> bool` | 右键「编辑图片」：直接编辑当前显示图对应的**真实文件**并覆盖回写。 |

##### `set_image_editable(editable: bool) -> None`

运行期改「是否可以编辑图片」：菜单项与弹窗按钮随之同步。

弹窗已建的就地更新；还没建也不要紧——:meth:`_open_zoom_popup`
每次打开都会按当前开关校准一次。

##### `edit_current_image() -> bool`

右键「编辑图片」：直接编辑当前显示图对应的**真实文件**并覆盖回写。

用户原则（2026-10-01）：图片编辑不是"本步骤看看"，各步骤改动要串成
一条链、最终落到 PDF。目标由 ``ZoomTarget.edit_path`` 决定——

- 显示的是**处理前**的图（如第三步「原图」）→ 改该源图文件；
- 显示的是**处理后**的图（如第三步「去底色结果」、第四步待打印图）
  → 改该结果文件（本步产出，下一步读的就是它）。

编辑器「完成」后：原子覆盖该文件 → ``_on_zoom_image_saved`` 通知宿主
刷新（尺寸 / 缩略图 / 各处大图）。返回是否真的写回了文件。

---

## `desktop.components.viewers.pdf_viewer`

源码：[`desktop/components/viewers/pdf_viewer.py`](../../desktop/components/viewers/pdf_viewer.py)

PDF 查看器：左侧页面缩略图 + 右侧大图。

### `class PdfViewerWidget(QWidget, WorkerHost, ZoomPopupMixin)`

PDF 查看器：左侧页面缩略图 + 右侧大图。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(placeholder: str='暂无源文件', parent=None)` | 初始化 PDF 查看器：左侧页缩略图条 + 右侧大图。 |
| `set_pdf(path: Path \| None, placeholder: str \| None=None, cache_dir: Path \| None=None) -> None` | cache_dir：页缩略图缓存目录（如 thumbnails/source、thumbnails/print）， |

##### `__init__(placeholder: str='暂无源文件', parent=None)`

初始化 PDF 查看器：左侧页缩略图条 + 右侧大图。

placeholder 为无 PDF 时的占位文案；缩略图/大图经 WorkerHost 异步
加载，并用缓存目录避免重复渲染。

##### `set_pdf(path: Path | None, placeholder: str | None=None, cache_dir: Path | None=None) -> None`

cache_dir：页缩略图缓存目录（如 thumbnails/source、thumbnails/print），
命中则直接使用，缺失的页渲染后补写。

⚠️ **缺页渲不渲要看缓存目录有没有别的生产者在填**（判据见
`_cache_is_being_filled`）：导入后台任务正在逐页写同一份缓存，
这里再跑一遍全量渲染 = 工作量翻倍 + 两个 PyMuPDF 循环互相抢 GIL，
界面直接冻住（2026-09-25 实测）。所以那时只做「只读 + 每秒回扫」，
生产者停手了才自己接手。

---

## `desktop.components.viewers.print_layout_canvas.canvas`

源码：[`desktop/components/viewers/print_layout_canvas/canvas.py`](../../desktop/components/viewers/print_layout_canvas/canvas.py)

``PrintLayoutCanvas`` 类头 + 初始化 + 对外 API（几何/鼠标/绘制在兄弟 Mixin）。

### `class PrintLayoutCanvas(GeometryMixin, MouseMixin, PaintMixin, QWidget)`

A4 纸上的图片拖拽/缩放/旋转画布；rect_changed 发出页面 mm 坐标。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(parent=None)` | — |
| `set_page(page_w_mm: float, page_h_mm: float, image: QImage \| None, rect_mm: Sequence[float], plan=None, keep_ratio: bool=True, rotate: float=0.0) -> None` | 设置页面尺寸、待绘制图片与初始图片框（页面 mm）。 |
| `zoom() -> float` | 当前缩放倍率（1.0 = 适应窗口 = 100%）。 |
| `zoom_in() -> None` | 放大到下一档。 |
| `zoom_out() -> None` | 缩小到上一档（最小停在适应窗口 100%）。 |
| `reset_zoom() -> None` | 回到适应窗口（100% 居中）。 |
| `wheelEvent(event) -> None` | 滚轮以光标为锚缩放页面画布（1.15^刻度，100%–400%）。 |
| `current_rect() -> list[float]` | 当前图片框（页面 mm），供宿主落盘前读取。 |
| `rotation() -> float` | 当前图片朝向（度，顺时针为正），供宿主落盘前读取。 |
| `set_rotation(degrees) -> None` | 程序化设置朝向：绕框心重算外接框，并立即上报（与拖钮同口径）。 |
| `resizeEvent(event) -> None` | Qt 事件覆写：尺寸变化时重算布局 / 重新缩放。 |
| `showEvent(event) -> None` | 显示时重算：首次进入第四步可能在布局完成前就 ``set_page`` 过， |

##### `set_page(page_w_mm: float, page_h_mm: float, image: QImage | None, rect_mm: Sequence[float], plan=None, keep_ratio: bool=True, rotate: float=0.0) -> None`

设置页面尺寸、待绘制图片与初始图片框（页面 mm）。

``plan`` 为 ``utils.page_layout.PrintPagePlan``：本控件据它画标题/
页码与「已跳过」提示——版面编辑不能只看图片，否则无从判断挪动后
会不会压到字。传 None 表示纯图片编辑（无标题/页码）。

``keep_ratio``（print 参数 `keep_ratio`）：True（默认）= 四角拖拽
**保持宽高比**、不提供四边手柄；False = 四角自由拉伸 + 上/下/左/右
四个边手柄可单独拉伸（与「铺满可用区域」的自动排版语义配套）。

``rotate``：图片朝向（度，顺时针为正）。坐标框是**旋转后**的外接框；
传入的 ``rect_mm`` 若与旋转后的比例不符（例如老数据），先等比收进
这个框（与 PDF / 效果预览同一份 ``fit_rotated_rect``）。

##### `showEvent(event) -> None`

显示时重算：首次进入第四步可能在布局完成前就 ``set_page`` 过，
那时 ``width()/height()`` 还是 0，``_px_per_mm`` 会退化为 1.0。
仅靠 resizeEvent 兜不住「已分配尺寸但从未显示」的情况。

---

## `desktop.components.viewers.print_layout_canvas.constants`

源码：[`desktop/components/viewers/print_layout_canvas/constants.py`](../../desktop/components/viewers/print_layout_canvas/constants.py)

``print_layout_canvas`` 的配色、手柄与旋转常量（各子模块共用）。

### 模块常量

| 名称 | 值 |
| --- | --- |
| HANDLE_RADIUS | `6` |
| MIN_RECT_MM | `2.0` |
| DISPLAY_IMAGE_EDGE | `2000` |
| EDGE_HIT_PX | `6` |
| ROTATE_KNOB_GAP | `26` |
| ROTATE_KNOB_RADIUS | `6` |
| ROTATE_ARC_GAP | `5.0` |
| ROTATE_ARC_START | `210` |
| ROTATE_ARC_BARB | `4.0` |
| PAN_KEEP_VISIBLE_PX | `48` |
| SNAP_DEGREES | `15.0` |

---

## `desktop.components.viewers.print_layout_canvas.geometry`

源码：[`desktop/components/viewers/print_layout_canvas/geometry.py`](../../desktop/components/viewers/print_layout_canvas/geometry.py)

画布几何：页面 mm ↔ 控件像素换算、旋转外接框、手柄/命中区。

### `class GeometryMixin(PrintLayoutCanvasHost)`

坐标换算与旋转几何（页面 mm、左上原点）。

---

## `desktop.components.viewers.print_layout_canvas.mouse`

源码：[`desktop/components/viewers/print_layout_canvas/mouse.py`](../../desktop/components/viewers/print_layout_canvas/mouse.py)

画布鼠标交互：拖移 / 缩放 / 旋转 / 双击 / 右键。

### `class MouseMixin(PrintLayoutCanvasHost)`

鼠标手势：框内移动、手柄缩放、旋转钮旋转。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `mousePressEvent(event) -> None` | Qt 事件覆写：按下（选中 / 开始拖拽或绘制）。 |
| `mouseMoveEvent(event) -> None` | Qt 事件覆写：移动（拖拽 / 缩放中的实时更新）。 |
| `mouseDoubleClickEvent(event) -> None` | 双击 → ``double_clicked``（宿主打开预览弹窗）。 |
| `contextMenuEvent(event) -> None` | 右键 → ``context_menu_requested``（宿主弹「预览图片 / 编辑图片」菜单）。 |
| `flush_pending() -> bool` | 把"还没松手"的拖动结果补发出去（关窗口/切步骤/切页时调）。 |
| `mouseReleaseEvent(event) -> None` | Qt 事件覆写：松开（提交本次编辑）。 |

##### `contextMenuEvent(event) -> None`

右键 → ``context_menu_requested``（宿主弹「预览图片 / 编辑图片」菜单）。

左键的拖拽/缩放不受影响（右键不参与编辑手势）；空页不弹菜单。

##### `flush_pending() -> bool`

把"还没松手"的拖动结果补发出去（关窗口/切步骤/切页时调）。

⚠️ 为什么需要（2026-09-26 审计）：`rect_changed` 只在 `mouseReleaseEvent`
里发（拖动过程中只 `update()` 重绘、不落盘）。于是「拖住图片框不放、
直接关窗口 / 返回列表」这一下改动就**永久丢失**，而且用户以为已经生效了
（画布上就是拖动后的样子）。这里主动补发一次，语义与正常松手完全一致。

返回 True 表示确实补发了一次（即存在未提交的改动）。

---

## `desktop.components.viewers.print_layout_canvas.paint`

源码：[`desktop/components/viewers/print_layout_canvas/paint.py`](../../desktop/components/viewers/print_layout_canvas/paint.py)

画布绘制：纸张、图片（含旋转）、标题/页码、手柄与旋转钮。

### `class PaintMixin(PrintLayoutCanvasHost)`

``paintEvent`` 与图片 / 旋转钮的绘制细节。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `paintEvent(event) -> None` | Qt 事件覆写：自绘控件外观（本项目控件不走样式表）。 |

---

## `desktop.components.viewers.print_preview.export`

源码：[`desktop/components/viewers/print_preview/export.py`](../../desktop/components/viewers/print_preview/export.py)

print 预览 Mixin：**导出与打印**。

把当前页导出为 A4 效果图 / 直接打印。（从 ``print_preview.py`` 拆出，2026-10-07；方法体逐字未改）。

### `class PrintExportMixin(PrintPreviewHost)`

把当前页导出为 A4 效果图 / 直接打印。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `export_current_effect(target: str \| Path) -> None` | 把**当前页**排进纸面后的 A4 效果图按 300dpi 写到 ``target``。 |

##### `export_current_effect(target: str | Path) -> None`

把**当前页**排进纸面后的 A4 效果图按 300dpi 写到 ``target``。

单页、不生成 PDF。走 worker 合成（与预览同一条 ``compose_print_page``
链路），所以"下载的图 = 屏幕上看到的效果"，只是精度与 PDF 同级而非
受屏幕像素限制。参数不合法/无条目时发 :attr:`export_failed`。

---

## `desktop.components.viewers.print_preview.layout`

源码：[`desktop/components/viewers/print_preview/layout.py`](../../desktop/components/viewers/print_preview/layout.py)

print 预览 Mixin：**版面规划与画布**。

把打印参数解成版面计划并交给版面画布显示。（从 ``print_preview.py`` 拆出，2026-10-07；方法体逐字未改）。

### `class PrintLayoutMixin(PrintPreviewHost)`

把打印参数解成版面计划并交给版面画布显示。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `reset_page_layout() -> None` | 「撤销本页修改」：清掉本页已存的逐图坐标与旋转，恢复默认排版。 |
| `refresh_layout() -> None` | 参数（纸张/方向）变化后刷新画布：保留已存坐标，仅重算页面尺寸。 |

##### `reset_page_layout() -> None`

「撤销本页修改」：清掉本页已存的逐图坐标与旋转，恢复默认排版。

判据与 ``_show_layout`` 同源：条目没有 ``rect`` 时就用当前 PDF排版参数
自动排出的 ``plan.image`` 作位置与大小（旋转归零）。清完重画当前页，
再经 ``layout_changed`` 让宿主把 print.json 落盘并标脏——与拖拽同一条
落盘链路（下一步「生成PDF」即按默认排版重出）。

---

## `desktop.components.viewers.print_preview.thumbs`

源码：[`desktop/components/viewers/print_preview/thumbs.py`](../../desktop/components/viewers/print_preview/thumbs.py)

print 预览 Mixin：**缩略图与排序**。

缩略图路径/批量加载/条目排序缓存同步。（从 ``print_preview.py`` 拆出，2026-10-07；方法体逐字未改）。

### `class PrintThumbsMixin(PrintPreviewHost)`

缩略图路径/批量加载/条目排序缓存同步。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `refresh_paths(paths) -> None` | **只重解这几张**待打印图的缩略图 + 当前页显示（不整列重建）。 |

##### `refresh_paths(paths) -> None`

**只重解这几张**待打印图的缩略图 + 当前页显示（不整列重建）。

上游（图片拼版）重存了某几页成品后会点名告诉这里"哪几张变了"（用户
2026-10-18：「那张图片变更……同时通知下一步要变更的图片」）。整列
``set_entries`` 会把列表清空重建、把当前页翻回第一页，而这里只动那几条
（按**条目身份令牌**回填，行号变了也不会写错行，见 ``_apply_page_thumb``）。

当前显示的就是其中一张时，顺带按新文件重载右侧（版面/效果/原图三种
模式都走 ``_load_display``）。

---

## `desktop.components.viewers.print_preview.widget`

源码：[`desktop/components/viewers/print_preview/widget.py`](../../desktop/components/viewers/print_preview/widget.py)

print 预览主控件 ``PrintPreviewWidget``：**装配点 + 展示主路径**。

从 ``print_preview.py`` 拆出（2026-10-07）。本文件放：类头（信号/类属性）、
``__init__``、动作按钮、条目增删、当前页展示（``_load_display`` 等），以及
宿主协议（``_zoom_index`` / ``_zoom_target`` / ``_on_zoom_image_saved``）。
缩略图、版面、导出分别由兄弟模块的 Mixin 提供；方法体逐字未改。

⚠️ 宿主协议三个方法必须**留在本类**（不能下沉到 Mixin）——它们要盖住
``ZoomPopupMixin`` 的同名默认实现，靠的是"本类方法优先于基类"。

### `class PrintPreviewWidget(PrintExportMixin, PrintLayoutMixin, PrintThumbsMixin, QWidget, ThumbsMixin, ZoomPopupMixin)`

PDF排版预览：左侧待打印缩略图条（可拖动排序）+ 右侧单页效果。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(empty_hint: str='暂无图片，请先完成去底色', params_provider: Callable[[], dict] \| None=None, thumb_provider=None, parent=None)` | 构建工具栏 + 左缩略图条 + 右效果预览。 |
| `set_entries(entries: list[dict]) -> None` | 重建列表：entries = [{file, label}]，可按条目自带 thumb 指定小图。 |
| `entries() -> list[dict]` | 当前视觉顺序的富条目列表。 |
| `count() -> int` | 列表当前条目数。 |
| `set_pdf_path(path: str \| Path \| None) -> None` | 记录已生成 PDF 的路径；宿主据此显示/隐藏右下方控制面板的下载按钮。 |
| `remove_selected() -> None` | 删除所有选中条目，未选中则通过 hint 信号提示。 |
| `print_current() -> None` | 公开入口：把当前页按 A4 效果送打印机（窗口菜单「打印图片」用）。 |
| `refresh_display() -> None` | 右侧参数变化后按最新参数重画当前页（不生成任何文件）。 |
| `release_buffers() -> None` | 离开本步骤：丢掉大图与整条缩略图位图（条目清单原地保留）。 |
| `navigate(forward: bool) -> None` | 方向键翻页（详情页 ←/→ 调用；联动预览刷新，见 ThumbStrip.navigate）。 |
| `export_default_name() -> str \| None` | 导出对话框的默认文件名；没有可导出的页时返回 None。 |

##### `__init__(empty_hint: str='暂无图片，请先完成去底色', params_provider: Callable[[], dict] | None=None, thumb_provider=None, parent=None)`

构建工具栏 + 左缩略图条 + 右效果预览。

params_provider: () -> print 参数字典；非法时抛异常（由本控件捕获
    并退回「原图」显示）。为 None 时关闭「打印效果」项。
thumb_provider: (path_text) -> Path | dict | None，可选的小图来源。

##### `print_current() -> None`

公开入口：把当前页按 A4 效果送打印机（窗口菜单「打印图片」用）。

与控件自己的「打印本页」按钮同一条实现（``_print_current``）；按钮
只管显隐/启用，动作本身不复制一份。

##### `release_buffers() -> None`

离开本步骤：丢掉大图与整条缩略图位图（条目清单原地保留）。

⚠️ 不需要 ``restore_buffers``：回到这一步时宿主**每次都重建**列表
（``_refresh_preview`` 无条件 ``set_entries``），图标与大图会自然重装。

---

## `desktop.components.viewers.rembg_viewer.core`

源码：[`desktop/components/viewers/rembg_viewer/core.py`](../../desktop/components/viewers/rembg_viewer/core.py)

``RembgPreviewWidget``：**装配点 + 基座 + 展示主路径**。

从 ``rembg_viewer.py`` 拆出（2026-10-07）。本文件放类头（信号/类属性）、
``__init__``、源切换与当前页展示、宿主协议（``_zoom_*``）；条目构建与缩略图
缓存在兄弟模块的 Mixin 里。方法体逐字未改。

### `class RembgPreviewWidget(EntriesMixin, ThumbsCacheMixin, QWidget, ThumbsMixin, ZoomPopupMixin)`

去底色预览：左侧输出条目列表 + 右侧单视图（去底色结果 / 原图切换）。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(empty_hint: str='暂无图片', image_editable: bool=True, parent=None)` | 构建缩略图条与「去底色结果 / 原图」切换行，默认显示去底色结果。 |
| `set_images(paths: list[Path \| str], rembg_dir: Path \| None, boxes_provider=None, border_provider=None, thumb_provider=None, single_column_book: bool=False, page_width_provider=None, side_for=None, force: bool=False, preview_dir: Path \| None=None) -> None` | 设置图片清单与去底色目录，重建输出条目并加载显示。 |
| `refresh_display() -> None` | 检测框/边距变化后，重建输出条目并按新区域重新加载。 |
| `release_buffers() -> None` | 离开本步骤：丢掉大图与整条缩略图位图（条目/当前行原地保留）。 |
| `restore_buffers() -> None` | 回来：按内存里的清单整条重装（图标 + 当前页大图）。 |
| `navigate(forward: bool) -> None` | 方向键翻页（详情页 ←/→ 调用；联动预览刷新，见 ThumbStrip.navigate）。 |
| `current_entry_path() -> str \| None` | 当前选中条目的源图路径（无条目时为 None）。 |
| `current_display_path() -> str \| None` | 当前**大图正在显示**的文件：结果态给结果图，原图态给源图。 |
| `show_live_pending() -> None` | 实时去底色正在计算：只在**下方说明行**给个反馈，**不动大图**。 |
| `show_live_failed(message: str) -> None` | 实时去底色**放弃**了（超时/连续失败）：说明行换成原因。 |
| `refresh_page(path_text: str) -> None` | 某文件被覆盖后刷新本查看器：受影响条目图标 + 当前大图。 |
| `result_dir() -> Path \| None` | 当前生效的去底色结果目录（未设置为 None）。 |
| `set_result_dir(path: Path \| None) -> None` | 执行**开始前**先把结果目录告诉查看器（边跑边出结果）。 |
| `set_preview_dir(path: Path \| None) -> None` | 只换**实时预览草稿**的来源（不重建条目、不动正式结果目录）。 |
| `clear_preview_dir() -> None` | 摘掉草稿来源（正式产物重新变成唯一来源）。 |
| `refresh_running_results(changed: set[str]) -> None` | 执行期间：某几页结果刚落盘 → 只刷**看得见**的那几条 + 当前大图。 |

##### `__init__(empty_hint: str='暂无图片', image_editable: bool=True, parent=None)`

构建缩略图条与「去底色结果 / 原图」切换行，默认显示去底色结果。

``image_editable``：**是否可以编辑图片**（对外接口参数，2026-10-09
用户）。False 时本控件只许预览——预览区右键不给「编辑图片」、放大
弹窗不给「编辑」按钮（图片去底色阶段两处入口都传 False）。

##### `set_images(paths: list[Path | str], rembg_dir: Path | None, boxes_provider=None, border_provider=None, thumb_provider=None, single_column_book: bool=False, page_width_provider=None, side_for=None, force: bool=False, preview_dir: Path | None=None) -> None`

设置图片清单与去底色目录，重建输出条目并加载显示。

``paths`` 为源图，元素允许是 ``str``（统一转 ``Path``，同
:meth:`desktop.components.viewers.ImageViewerWidget.set_images`）；
``rembg_dir`` 为去底色结果目录（存在才显示结果）；
各 provider 给出检测框 / 边距 / 缩略图来源。

``preview_dir``：**实时调整的草稿目录**。里面的同名文件优先级高于
``rembg_dir`` 的正式成品。宿只在**本步还没跑成功过**时传它（那段
时间下游本来就没有输入）；跑成功过之后单张调整直接覆盖正式成品，
草稿目录退休（见 ``store.rembg_preview_dir`` / ``page_preview``）。

``single_column_book``＋``page_width_provider``：整本书是否已判定为
**单栏书**（``utils.book_layout``）。为真时「单个宽框」的半幅页要按
整幅走（不拆 ``-l``/``-r``）——**必须与提交派生用同一个判据**，
否则预览显示 ``0007-l``、成品却是 ``0007.png``。

``side_for``：``(path) -> "left"|"right"|None``，用户在**半幅页**上指定
的左右。给了指定就不做单栏归一化（那是在说"这页其实是某一边"）。

``force``：清单与参数都没变时也把条目**整条重装**（重解缩略图、按最新
参数重合成）——上游产物被同名覆盖后条目图标会一直停在旧图上，由宿主按
"内容指纹变了没有"（``desktop.utils.files.dir_content_signature``）
决定要不要传（不是每次刷新都强制）。

##### `release_buffers() -> None`

离开本步骤：丢掉大图与整条缩略图位图（条目/当前行原地保留）。

去底色的缩略图是**现场合成**的（源图 + 效果），比普通缩略图更贵；
这些位图离开后没人用，回来由 ``set_images`` 按释放标记整条重装。

##### `current_display_path() -> str | None`

当前**大图正在显示**的文件：结果态给结果图，原图态给源图。

「编辑 → 下载/打印图片」按用户此刻看到的形态取图（``_resolve_source``
与主预览共用同一份判定，不另写一套）。

##### `show_live_pending() -> None`

实时去底色正在计算：只在**下方说明行**给个反馈，**不动大图**。

⚠️ 算完宿主调 :meth:`refresh_display`：本步跑成功过时结果**就是**正式
成品（覆盖同名页，下游同步可见），没跑过时才是草稿（``preview_dir``）。

##### `show_live_failed(message: str) -> None`

实时去底色**放弃**了（超时/连续失败）：说明行换成原因。

2026-11-30：实时链路有了兜底超时，超时后必须把"正在按新参数去底色…"
换掉——否则页面永远停在"正在算"，用户以为程序死了。

##### `refresh_page(path_text: str) -> None`

某文件被覆盖后刷新本查看器：受影响条目图标 + 当前大图。

由宿主在缩略图重生成完毕后调用；路径与本查看器无关时是空操作。

##### `set_result_dir(path: Path | None) -> None`

执行**开始前**先把结果目录告诉查看器（边跑边出结果）。

与 :meth:`set_images` 的差别：不重建条目/不重装缩略图条，只换结果来源
并重载当前大图。去底色每页产物一落盘，宿主就能调
:meth:`refresh_running_results` 把该页刷成"去底色结果"。

##### `set_preview_dir(path: Path | None) -> None`

只换**实时预览草稿**的来源（不重建条目、不动正式结果目录）。

独立功能页用：它的草稿落在 ``singletask/<功能>/preview/<源>/``，
换源才换目录；既没有任务号，也不该把草稿当成 ``rembg_dir``（那会让
「原图/去底色结果」的分段开关误以为这一页已经执行过）。

与 :meth:`set_result_dir` 相反：这里**不碰** ``_rembg_dir``，
只把 ``_preview_dir`` 换上并重载当前页。

##### `refresh_running_results(changed: set[str]) -> None`

执行期间：某几页结果刚落盘 → 只刷**看得见**的那几条 + 当前大图。

用户 2026-10-21：「去底色步骤分批处理，能阶段反馈效果，不卡顿」。

⚠️ **不做 ``set_images`` 整条重建**：那样每次刷新都会重建整条缩略图条、
把当前页翻回第一条，千页时还会重解一遍窗口——比刷新本身还贵。
这里只点名叫停那几张（宿主按 ``page_done`` 事件攒批后传路径集合），
看不见的行等用户滚过去时由窗口装载器按最新结果现合成（收尾时宿主
还会整条重装一次，兜住一切漏刷）。

---

## `desktop.components.viewers.rembg_viewer.entries`

源码：[`desktop/components/viewers/rembg_viewer/entries.py`](../../desktop/components/viewers/rembg_viewer/entries.py)

``RembgPreviewWidget`` Mixin：**条目构建**。

把「原图 + 结果」拼成条目（从 ``rembg_viewer.py`` 拆出，2026-10-07）。
2026-10-22 起没有 area：检测出几个框就是几条条目，每条对应一张裁好的图。

### `class EntriesMixin(RembgViewerHost)`

把「原图 + 结果」拼成条目（含尺寸键、检测框）。

---

## `desktop.components.viewers.rembg_viewer.thumbs`

源码：[`desktop/components/viewers/rembg_viewer/thumbs.py`](../../desktop/components/viewers/rembg_viewer/thumbs.py)

``RembgPreviewWidget`` Mixin：**缩略图缓存**。

缩略图批量加载与缓存回填/重渲。（从 ``rembg_viewer.py`` 拆出，2026-10-07；方法体逐字未改）。

### `class ThumbsCacheMixin(RembgViewerHost)`

缩略图批量加载与缓存回填/重渲。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `set_cached_thumbs(mapping: dict[str, str]) -> None` | 告诉本控件哪些图已有缓存小图（``真实图路径 → 缓存路径``）。 |
| `set_cached_thumb(path_text: str, cache: str) -> None` | **单张**：记下它的缓存小图并只刷相关条目 + 当前大图。 |
| `reload_thumb(path_text: str) -> None` | 某张图的**文件内容**被覆盖后：丢掉它的缓存映射并按新文件重取。 |

##### `set_cached_thumbs(mapping: dict[str, str]) -> None`

告诉本控件哪些图已有缓存小图（``真实图路径 → 缓存路径``）。

用户 2026-10-03：所有独立任务左栏都显示缩略图，且统一缓存在
``~/Documents/gujitools/singletask``。这里**只换缩略图来源**、不动条目与
大图——所以宿主渲好一张就能立刻刷那一条（``refresh_page``），
不必重建整个缩略图条。

⚠️ 缓存里存的是**整页**小图；条目若按检测框裁了一块/合成区域
（area=1 的 ``-l``/``-r``），仍由 :meth:`_load_page_thumbs` 走区域合成
——只是输入图从「原图」换成「已缩好的整页小图」，省掉整张解码。

⚠️ 语义是**整体替换**（调用点给的就是完整的映射）。只更新一条请用
:meth:`set_cached_thumb`。

##### `set_cached_thumb(path_text: str, cache: str) -> None`

**单张**：记下它的缓存小图并只刷相关条目 + 当前大图。

与 :meth:`set_cached_thumbs` 的差别是**合并一条**而不是整体替换——
宿主在"某张图被编辑后重渲缩略图"这条路上只关心这一条，整体替换会
把其余条目的缓存映射一起丢掉（它们随后只能回落去解码原图）。

##### `reload_thumb(path_text: str) -> None`

某张图的**文件内容**被覆盖后：丢掉它的缓存映射并按新文件重取。

⚠️ 与 :meth:`desktop.components.viewers.ImageViewerWidget.reload_thumb`
同一个理由：缓存文件名带**大小**，编辑改了像素尺寸就换了文件名，
留着旧映射会一直显示覆盖前的缩略图。

---

## `desktop.components.viewers.thumb_strip`

源码：[`desktop/components/viewers/thumb_strip.py`](../../desktop/components/viewers/thumb_strip.py)

垂直缩略图条控件。

### 模块常量

| 名称 | 值 |
| --- | --- |
| LABEL_SIDE_MARGIN | `4` |
| LABEL_EXTRA_H | `8` |
| SELECT_RADIUS | `5` |
| SELECT_BORDER | `2` |
| HOVER_FILL_ALPHA | `140` |
| ITEM_PAD | `6` |
| ITEM_PAD_TOP | `12` |

### `class ThumbStrip(QListWidget)`

垂直缩略图条：图标在上、标签在下，加载完成前显示占位图。

默认**不可拖动**（前三步的页面顺序由数据层决定）；第四步的待打印
列表调 ``set_reorderable(True)`` 打开内部拖放排序，顺序变化发
``order_changed``。

⚠️ 条目尺寸只有一个事实来源（本类的 ``ICON_SIZE`` / ``GRID_SIZE`` /
``STRIP_WIDTH`` / ``DECODE_EDGE``）：调用方解码缩略图时必须用
``DECODE_EDGE`` 当"最长边"，不要写字面量 96——竖开本页面受**高度**
约束，解码边取小了缩略图就只剩条目宽度的一半（缩略图看起来"没占满"）。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `decode_edge(dpr: float=1.0, base: int \| None=None) -> int` | 按 dpr 给出的缩略图**解码最长边**（调用方在**主线程**算好后传进 worker）。 |
| `__init__(parent=None)` | 初始化条目尺寸与流式布局；当前行变化发出 current_path_changed(行号, 路径)。 |
| `wheelEvent(event) -> None` | 滚轮按**条目**翻页：一格滚轮 = ``WHEEL_STEP_ITEMS`` 个条目。 |
| `ensure_row_visible(row: int \| None=None) -> None` | 把第 ``row`` 条（``None`` = 当前行）滚进视口，滚动区里看得见为止。 |
| `set_reorderable(on: bool) -> None` | 打开/关闭条目内部拖放排序（第四步待打印列表用）。 |
| `move_row(row: int, delta: int) -> bool` | 把第 ``row`` 条上移/下移 ``delta`` 个位置；越界不动（返回 False）。 |
| `set_deletable(on: bool) -> None` | 打开/关闭 Delete/Backspace 删除（只发信号，删不删由宿主定）。 |
| `startDrag(supported_actions) -> None` | 拖起缩略图时带上一张**半透明快照**跟着鼠标走。 |
| `dragEnterEvent(event) -> None` | Qt 事件覆写：拖入时校验并接受拖放。 |
| `dragMoveEvent(event) -> None` | Qt 事件覆写：拖动过程中更新落点提示。 |
| `dragLeaveEvent(event) -> None` | — |
| `dropEvent(event) -> None` | 内部拖动松手：按算好的落点搬条目（落点线所见即所得）。 |
| `paintEvent(event) -> None` | Qt 事件覆写：自绘控件外观（本项目控件不走样式表）。 |
| `navigate(forward: bool) -> None` | 方向键翻页：移动当前行（夹在两端，不回绕）。 |
| `keyPressEvent(event) -> None` | Delete/Backspace → ``delete_requested``。 |
| `release_icons() -> None` | 把**所有**条目的缩略图换回共享占位图（离开步骤时释放解码位图）。 |
| `add_placeholder(text: str) -> None` | 追加一个纯文字占位条目（无图标，如"缩略图加载中…"）。 |
| `add_page_item(label: str, path: str='') -> None` | 新增一个带占位图的条目，缩略图就绪后由 set_item_icon 替换。 |
| `set_item_icon(index: int, image, path: str, label: str) -> None` | 替换某条目的图标/文字/路径（缩略图异步就绪后回调）。 |
| `visible_row_range() -> tuple[int, int]` | 当前**看得见**的首/末行号（闭区间；空列表返回 ``(0, -1)``）。 |
| `is_row_visible(row: int) -> bool` | 第 ``row`` 条此刻是否在可见窗口内（含边界）。 |

##### `decode_edge(dpr: float=1.0, base: int | None=None) -> int`

装饰器：`staticmethod`

按 dpr 给出的缩略图**解码最长边**（调用方在**主线程**算好后传进 worker）。

``base`` 是逻辑像素下的基准边，默认取 ``DECODE_EDGE``（= 图标框长边）。

⚠️ 高分屏下条目本身是按 dpr 放大绘制的，只解码到逻辑尺寸就等于让 Qt
再放大一次 → 缩略图发糊。这与右侧大图 ``ImageView.preview_edge`` 是
同源问题（那边实测 150% 缩放下锐度差 7.6 倍）。

##### `__init__(parent=None)`

初始化条目尺寸与流式布局；当前行变化发出 current_path_changed(行号, 路径)。

⚠️ 必须监听 ``currentRowChanged`` 而不是只接 ``itemClicked``：
键盘翻页（方向键 / PageUp / PageDown）与程序化 ``setCurrentRow``
只会改 currentRow、**不产生点击**，只接 itemClicked 就会出现
「翻页了但右侧预览不更新，切到别的视图模式再切回来才正常」。

##### `wheelEvent(event) -> None`

滚轮按**条目**翻页：一格滚轮 = ``WHEEL_STEP_ITEMS`` 个条目。

刻意不调 ``super()``：Qt 那条路径按 singleStep / 系统"滚动行数"算步长
（见 WHEEL_STEP_ITEMS 的说明），会把一格变成十几页。这里自己算目标行号
并把该行落到顶端，翻页量恒定。

##### `ensure_row_visible(row: int | None=None) -> None`

把第 ``row`` 条（``None`` = 当前行）滚进视口，滚动区里看得见为止。

与 ``ImpositionPageList.ensure_visible`` 同一口径：只在**整条不完全
可见**时才滚（``EnsureVisible`` 的语义），已经看得见就一点不动。

##### `move_row(row: int, delta: int) -> bool`

把第 ``row`` 条上移/下移 ``delta`` 个位置；越界不动（返回 False）。

右键「上移 / 下移」走这里。条目高度逐条不同，重排后滚轮用的前缀和
必须作废（``_invalidate_prefix``）；当前行跟到新位置，右侧预览随之翻页。

##### `startDrag(supported_actions) -> None`

拖起缩略图时带上一张**半透明快照**跟着鼠标走。

Qt 默认的 InternalMove 拖动没有任何"拿起来"的反馈（IconMode 下尤其
像"条目凭空消失"）；这里自己建 QDrag，MIME 仍取模型的（落点搬运由
``dropEvent`` 完成）。

##### `navigate(forward: bool) -> None`

方向键翻页：移动当前行（夹在两端，不回绕）。

主预览的方向键导航入口——「焦点在哪里，哪里就切换」：焦点在主界面
的非输入控件上时由详情页转到这里（四个步骤的预览组件共用本方法）；
焦点落在本条上时 QListWidget 的方向键本来就移动选择，语义一致。
``setCurrentRow`` 会触发 ``currentRowChanged``，预览刷新由各组件
既有的联动完成。

##### `keyPressEvent(event) -> None`

Delete/Backspace → ``delete_requested``。

⚠️ 第四步工具条的提示写着「Delete 删除选中」，原先没有任何地方接这个
键——提示是空头支票，按下去毫无反应。这里只负责把键翻成信号，
「删哪些、要不要落盘」仍归宿主（``PrintPreviewWidget.remove_selected``）。

##### `release_icons() -> None`

把**所有**条目的缩略图换回共享占位图（离开步骤时释放解码位图）。

条目的 QIcon 是"解码一次就存进去"的：几十页就是几十 MB，而重建
成本只是重新从缓存小图解码（几十 ms/页，且分批）。离开这一步时丢掉，
回来由宿主重装（见各预览控件的 ``release_buffers``/``restore_buffers``）。

⚠️ 只换图标，**不动 sizeHint / 文字 / 当前行**：条目高度是按真实图
比例算过的，一起收回去会让整列缩回占位高度，用户滚到的位置跟着漂；
而 ``add_page_item`` 之后再回来重装时，行号与选中也要原地不动。

##### `add_page_item(label: str, path: str='') -> None`

新增一个带占位图的条目，缩略图就绪后由 set_item_icon 替换。

占位图按满框（ICON_SIZE）给 sizeHint——此时还不知道这张图的宽高比；
真实缩略图一到就由 set_item_icon 按实际比例改小。

##### `set_item_icon(index: int, image, path: str, label: str) -> None`

替换某条目的图标/文字/路径（缩略图异步就绪后回调）。

⚠️ **条目变矮会把当前行挤出视口**（2026-11-21 实测）：占位图按满框给
sizeHint（高 182），真实缩略图一到就按比例改小（宽页只剩 ~80）。当前行
**上方**那几条一变矮，它们之后的所有条目在像素上整体上移，而滚动条的
值是像素——当前行就跑到视口上面去了（实测第 51 条直接从视口消失，且
滚动条已到 max）。所以这里先记下"改之前当前行是看得见的"，改完让
:meth:`_restore_current_visible` 补一拍复核；只有**改之前就看得见**才补，
用户自己滚走看别处时不会被拽回来。

##### `visible_row_range() -> tuple[int, int]`

当前**看得见**的首/末行号（闭区间；空列表返回 ``(0, -1)``）。

缩略图按可见窗口懒加载（见 ``ThumbsMixin``）：只有这个区间（外加上下
预取边距）里的条目才值得解码。千页书一次性把缩略图全解出来，即使分批
也会长时间占着一个核——用户实际只看得见首屏那几行。

⚠️ 视口高为 0（控件还没 show / 离屏自测）时退化成"返回首行"：调用方
自己会加预取边距，不会变成一张都不加载。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `label_band(fm: QFontMetrics) -> int` | 文字行高度：**按字体实际行高**算，绝不低于 ``ThumbStrip.LABEL_H``。 |
| `thumb_item_height(display_h: int, fm: QFontMetrics) -> int` | 条目高度 = 图实际显示高（夹在 ``[MIN_DISPLAY_H, ICON_SIZE.height()]``） |

#### `label_band(fm: QFontMetrics) -> int`

文字行高度：**按字体实际行高**算，绝不低于 ``ThumbStrip.LABEL_H``。

这是"文字只显示半截"的唯一防线（用户 2026-11-29 截图）：文字行高度一旦
按某个固定常数给（早先 ``LABEL_H=24``、后来给页码列表的 ``32``），字体一
变大（系统字体、样式表 font-size、高分屏换算差异）行高就会超过它，Qt 只会
把多出来的部分**从底部裁掉**——看起来就是"文字只剩上半截"。

改成"常数只是下限 + 跟随字体行高"之后，任何字体下都留得够。

#### `thumb_item_height(display_h: int, fm: QFontMetrics) -> int`

条目高度 = 图实际显示高（夹在 ``[MIN_DISPLAY_H, ICON_SIZE.height()]``）
+ 文字行 + 上留白（``ITEM_PAD_TOP``）+ 下留白（``ITEM_PAD``）。

条目高度与 :class:`_ThumbDelegate` 画图标/文字用的是同一套数：图标区
上边让出 ``ITEM_PAD_TOP``、左右与下边各让出 ``ITEM_PAD``，文字行在图标
之下——两处一旦各算一份就会出现"文字比留白高 ⇒ 底部被裁掉半行"
（2026-11-29 截图）。

---

## `desktop.components.viewers.thumbs_loader`

源码：[`desktop/components/viewers/thumbs_loader.py`](../../desktop/components/viewers/thumbs_loader.py)

缩略图异步装载混入：为 ThumbStrip **按可见窗口**懒加载图片缩略图。

⚠️ 为什么必须按窗口、不能全量
    一次性把全部页面丢给一个 worker，worker 会在紧循环里连续做
    「QImageReader 缩放解码 + SmoothTransformation」，一个核直接打满——
    用户感知是「刚点进详情页，风扇突然转快」。

    早先的折中是「分批补齐」（首批 10、之后每批 12、间隙 150ms）：单批小了，
    但**仍然会把 1000+ 页全部解完**——一本千页书要持续解码十几秒，用户实际
    只看得见首屏那几行。2026-10-21 用户口径：

    > 所有步骤缩略图不用全部一次加载

    所以现在只在**可见窗口**（视口首末行）上下各留一点预取边距内解码；
    用户滚动到哪里，才补哪一段。不滚就永远不会为看不见的页付 CPU。

### `class ThumbsMixin(WorkerHost)`

为持有 ThumbStrip 的查看器提供**可见窗口**缩略图加载。

子类可以直接用基类的 :meth:`_load_thumbs`，也可以走
:meth:`_load_thumbs_chunked` 自带 worker 工厂与回调（print/rembg 需要
带 edge / effects / 自定义标签，都是走后者）。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `shutdown_workers() -> None` | 停掉窗口定时器、断开图条滚动信号，再走基类的线程收尾。 |

---

## `desktop.components.yolo_export_dialog`

源码：[`desktop/components/yolo_export_dialog.py`](../../desktop/components/yolo_export_dialog.py)

「导出YOLO标注」的弹窗：选导出目录 + 填名称（父节点名 = 文件名前缀）。

用户 2026-10-16 定的三条：

1. 点按钮**先弹窗**（不是直接开导）；
2. **名称**一个字段，同时当导出目录下的**父节点名**与**文件名前缀**——
   填 ``b1`` 就是 ``b1-1.jpg`` / ``b1-1.txt``（``x`` 是**页序序号**，从 1 起）；
3. 弹窗里有「取消」「确认导出」两个按钮。

外壳用 :func:`desktop.components.dialog_shell.shell_dialog`（仓库里"标题 + 内容
+ 底部按钮"的唯一实现），本模块只提供里面的**内容面板**与一个
:func:`ask_yolo_export` 入口。

⚠️ 「导出目录」由调用方从**上次记住的值**回填（任务级 / 独立任务级各记一份，
见 ``desktop/store/ui_state.py`` 与 ``desktop/utils/files.py``）；调用方给空时
本模块自己兜底成**文档目录**（用户 2026-10-16：「导出目录默认是 ~/Documents」）
——本模块不认识存储，只认"拿到什么显示什么 + 空值怎么兜"。「名称」的默认值
（任务号 / 源名）由**宿主**给，因为只有它知道当前是哪本书。

### `class YoloExportPanel(QWidget)`

导出参数面板：导出目录（只读 + 选择…）+ 名称 + 落点预览。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(directory: str \| Path \| None=None, name: str='', parent=None)` | ``directory`` / ``name`` 是回填值（上次记住的那一份）。 |
| `directory() -> str` | 当前导出目录（空串 = 还没选）。 |
| `name() -> str` | 当前名称（空串 = 还没填）。 |
| `values() -> tuple[str, str]` | ``(名称, 导出目录)``。 |
| `set_warning(text: str) -> None` | 在面板里写一行红色提示（空串则隐藏）。 |

##### `__init__(directory: str | Path | None=None, name: str='', parent=None)`

``directory`` / ``name`` 是回填值（上次记住的那一份）。

⚠️ ``directory`` 为空时默认**文档目录**（``default_open_dir()``，用户
2026-10-16：「导出目录默认是 ~/Documents」）——留一个空输入框等于让用户
每次都从零点起；文档目录是所有"我要导出去的东西"的共同起点。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `ask_yolo_export(parent, directory: str \| Path \| None=None, name: str='') -> tuple[str, str] \| None` | 弹「导出YOLO标注」窗。 |

#### `ask_yolo_export(parent, directory: str | Path | None=None, name: str='') -> tuple[str, str] | None`

弹「导出YOLO标注」窗。

返回 ``(名称, 导出目录)``；用户点「取消」（或直接关窗）返回 ``None``。

⚠️ 校验放在 ``on_ok`` 里（而不是"关完再看"）：名称或目录空着时**不关窗**，
把红色提示写在面板里让用户当场补——关掉再弹一次抱怨"没填名称"很烦人。

---

## `desktop.entry`

源码：[`desktop/entry.py`](../../desktop/entry.py)

gujitools 桌面端入口的路由实现体（GUI / worker / 扫描子进程）。

⚠️ 从顶层 ``desktop.py`` 迁入：``desktop.py`` 与 ``desktop/`` 包同名，Python 解析
``import desktop`` 永远得到**常规包**，所以 desktop.py 的 main() 在打包后无法被
其它编译模块按名导入。``desktop.py`` 保留为薄壳，源码运行（``python desktop.py``
或 ``hupper -m desktop``）行为不变。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `main() -> int` | 桌面端统一入口：按参数路由到 GUI / worker / 扫描子进程。 |

#### `main() -> int`

桌面端统一入口：按参数路由到 GUI / worker / 扫描子进程。

若命令行含 ``--worker`` 则作为 GUI 子进程执行 desktop.worker.main()，
``--scan-fonts`` 作为字体扫描子进程（GUI 侧派生，见
``desktop.services.font_catalog``），否则启动 GUI（desktop.app.main()）。
返回值为进程退出码。

---

## `desktop.modules`

源码：[`desktop/modules/__init__.py`](../../desktop/modules/__init__.py)

独立功能模块包：**左侧导航**里的每个条目对应一个模块。

设计目标（用户 2026-10-02 要求）：
「使用 qfluentwidget 组件，左侧开发「图片提取 / 去底色 / 拼图」等模块功能，
这些功能**独立**，但是**复用先有功能**。」

两个关键词决定了这一层的形状：

- **独立**：每个模块是一个自包含的 ``QWidget`` 页面，只依赖
  ``desktop.components.*`` / ``desktop.services.*`` / ``functions.*`` 这些
  **共享底座**；模块之间**零 import 依赖**，也不依赖 ``TaskDetailPage``
  （那条「任务 → 四步」的重编排流程）。删掉一个模块只需从 :data:`MODULES`
  里去掉一行，其余代码一行都不用动。
- **复用**：模块页面**不重新发明控件**——参数表单直接用现成的
  ``ExtractPanel`` / ``RembgPanel``，拼版用现成的 ``ImpositionViewWidget`` +
  ``ImpositionPanel``，执行直接调 ``functions.get_function()``。新增模块的
  成本因此只有「选文件 + 放控件 + 起线程」这一层胶水。

壳层（``desktop/shell.py``，住在包根：它要挂 pages，不能住进本包）只从本模块拿**元数据**（key/标题/图标/
工厂），从不 import 具体页面——工厂是惰性的，只有用户真正点进某个模块时
才触发那个页面的 import。这与 ``desktop.pages`` 的 PEP 562 惰性导出同一套路：
启动时不该为「用户可能不点」的模块付构造/导入开销。

### `class Module`

左侧导航的一个模块条目（纯元数据，不含任何控件/导入）。

- ``key``：唯一路由键，同时用作 ``QStackedWidget`` 的寻址依据；
- ``title``：导航栏文案；
- ``icon``：``nav_icon`` 字符串（``FluentIcon`` 成员名或 ``svg:名字`` 自绘图），
  壳层经 ``desktop.ui.icons.resolve_nav_icon`` 解析成图标对象
  （延迟到壳层再取，避免这里 import 重物）；
- ``subtitle``：页头副标题；
- ``factory``：``() -> QWidget``，**首次进入该模块时才调用**。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `module_by_key(key: str) -> Module \| None` | 按路由键取模块元数据；不存在返回 None（调用方自己决定怎么提示）。 |

---

## `desktop.modules.base`

源码：[`desktop/modules/base.py`](../../desktop/modules/base.py)

独立模块页面的**基类**：把「页头 + 左预览 + 右控制 + 日志」这套骨架收在一处。

为什么需要它（而不是每个模块各写一遍 QVBoxLayout）：

- 三个模块（图片提取 / 去底色 / 拼图）的**外壳**长得一样——都是「选文件 →
  调参数 → 出结果」。骨架统一后，模块页只剩「参数面板是谁、执行怎么跑」两件事，
  新增模块的成本降到几十行；
- 骨架统一也保证了**左导航切换时页面不跳变**：三页的页头高度、内容内边距、
  控制列宽度都来自同一组常量（``desktop.ui.theme``）。

⚠️ 本类**只依赖共享底座**（``desktop.ui.*``、``desktop.workers``），不 import
任何模块页、不 import ``TaskDetailPage``——「模块独立」这条底线由本文件守住。

### `class ModulePage(QWidget, WorkerHost)`

独立模块页面骨架：页头（标题 + 副标题 + 操作区）+ 左右两栏 + 状态行。

子类需要做的三件事：

1. ``TITLE`` / ``SUBTITLE``：页头文案（``__init__`` 里已经摆好控件，
   有需要在构建后改文案的走 ``self.header.title_label``）；
2. ``_build_preview()``：左栏预览控件（**必须实现**，返回 QWidget）；
3. ``_build_control()``：右栏控制控件（**必须实现**，返回 QWidget）。

``status(text)`` 往页头的状态行写字，``toast(kind, title, content)`` 弹
InfoBar —— 这两个是各模块反馈执行结果的标准出口，别自己 new InfoBar。

⚠️ **初始只显示大输入区**（用户 2026-10-03）：

    > 初始就只有一个输入框，下面的操作面板和预览这些都要选择输入文件后
    > 才显示出来

所以左右分栏与日志区在构造完成后就被收起来，由
:meth:`show_workspace` / :meth:`sync_workspace_visible` 在"用户真的给了
输入"之后才点亮。⚠️ 收起来的只是**可见性**，控件照旧构造 —— 惰性构造
会让各模块页的控件引用（``self.viewer`` / ``self.control``…）在
``_on_source_changed`` 里才存在，而那个信号恰好在构造期之后才发，
早绑信号会 AttributeError；而且隐藏的控件不占布局，首帧也更快。

子类**只需在"源变了"的回调里调一次**
:meth:`sync_workspace_visible`（传"有没有源"），清空源时传 ``False``
就自动收回去。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(parent=None)` | 组装骨架：页头 → 整幅输入区（可选）→ 左右分栏 → 状态行。 |
| `show_workspace(shown: bool) -> None` | 显隐"操作界面"（左右分栏 + 日志区）。 |
| `sync_workspace_visible(has_source) -> None` | 按"当前有没有源"开关操作界面（各模块在源变化时调一次即可）。 |
| `workspace_shown() -> bool` | 操作界面当前是否显示（自测与截图脚本用）。 |
| `release_buffers() -> None` | 离开本页：丢掉预览控件里**可重建的位图**（用户 2026-11-21）。 |
| `restore_buffers() -> None` | 重新装回预览位图（控件未释放时是空操作）。子类可覆写补自己的活。 |
| `showEvent(event) -> None` | 页面重新显示：把切走时释放掉的位图按原清单装回来。 |
| `dragEnterEvent(event) -> None` | 拖到页面空白处：当作拖向输入区（点亮它），避免"拖上去没反应"。 |
| `dragMoveEvent(event) -> None` | 拖拽移动中：保持接受（Qt 要求显式接受才会给 drop）。 |
| `dragLeaveEvent(event) -> None` | 拖出页面：熄灭输入区高亮。 |
| `dropEvent(event) -> None` | 松手：把路径交给输入区，由它按步骤规则归一成源。 |
| `status(text: str, kind: str='info') -> None` | 写页头状态行；``kind`` 取 info/success/warning/error 决定颜色。 |
| `toast(kind: str, title: str, content: str) -> None` | 弹 InfoBar；实现收在 :mod:`desktop.ui.toast`（与详情页 ``_toast`` 共用）。 |
| `log(text: str) -> None` | 往底部日志区追加一行（**攒批**：见 :mod:`desktop.ui.log_throttle`）。 |
| `flush_logs() -> None` | 把日志合并器里压着的行立刻落笔（收尾 / 关页时调，别让日志少一截）。 |
| `closeEvent(event) -> None` | 关闭时收尾后台线程，避免解释器退出时被强杀（同详情页规矩）。 |

##### `show_workspace(shown: bool) -> None`

显隐"操作界面"（左右分栏 + 日志区）。

初始为 ``False``（用户 2026-10-03：「初始就只有一个输入框，下面的操作
面板和预览这些都要选择输入文件后才显示出来」）。有输入之后由
:meth:`sync_workspace_visible` 打开。

大输入区同时切成**独占模式**（自己撑满整幅，见
:meth:`desktop.steps.source_zone.SourceZone.set_solo_mode`）——
否则收起分栏后页面上半屏是框、下半屏一片空白，看着像没加载完。

##### `sync_workspace_visible(has_source) -> None`

按"当前有没有源"开关操作界面（各模块在源变化时调一次即可）。

``has_source`` 传 ``Path`` / ``None`` 都行，判的是"是不是空"。

##### `release_buffers() -> None`

离开本页：丢掉预览控件里**可重建的位图**（用户 2026-11-21）。

独立功能页是**常驻实例**（切走不销毁，下次还要用），但预览区的大图
与整条缩略图位图留着的唯一意义是"下次回来快一点"；一本古书动辄几十
上百 MB，留着就是"越用越大"。回来由 :meth:`showEvent` 按原清单重装。

⚠️ 控件属性名按惯例是 ``viewer``（步骤页）或 ``view``（拼版页）——
这里两个都探，子类不必为了释放改名。这是**能力探测**，不是取业务
数据，和"禁 getattr 探测 LazyPanelHost"那条纪律无关。

⚠️ ``GUJI_NO_RELEASE_BUFFERS=1`` 可跳过（对照实验开关，2026-11-22：
隔离「离开即释放」与 use-after-free 的因果关系，见详情页同名开关）。

##### `showEvent(event) -> None`

页面重新显示：把切走时释放掉的位图按原清单装回来。

⚠️ 只在**确实释放过**时才重装：首次显示也走 ``showEvent``，那时
什么都没有可装，白跑一遍 ``_refresh_*`` 会多做一次整页刷新。

##### `log(text: str) -> None`

往底部日志区追加一行（**攒批**：见 :mod:`desktop.ui.log_throttle`）。

⚠️ 用 ``append`` 而不是 ``appendPlainText``：日志区换成了
:class:`desktop.components.log_panel.LogPanel`，它的文本域是
qfluentwidgets 的 ``TextEdit``（与详情页同款），只有 ``append``。

⚠️ 走 ``self._logs`` 而不是直接 ``log_view.append``：逐页打印的阶段
一秒能来几十上百行，合并成一次 append 才不会把主线程拖在文档布局上。
收尾/关页要 :meth:`flush_logs` 把压着的行落笔。

### `class StepModulePage(ModulePage)`

**带完整步骤控制**的模块页：绝大多数步骤页的直接基类（需求 2 的落点）。

一个"独立步骤"的页面真正只差两件事：

1. 左栏用哪个预览控件（:meth:`_build_preview`）；
2. 跑完之后怎么把产物交给它（:meth:`on_result`）。

其余全是**每个步骤都一样**的外设：摆一块横跨整幅的大输入区、建
:class:`~desktop.steps.control.StepControl`（参数 + 输出目录 + 执行/中断）、
把控制区的状态/日志/失败接到页面的反馈出口、源变了怎么改副标题与显隐、
收尾执行线程。这些此前在 extract/rembg/print/detect 四个页面里**逐字抄了
四遍**——加第五个步骤就再抄一遍。现在全部收在这里。

子类要做的**全部**事情：

.. code-block:: python

    class MyPage(StepModulePage):
        SPEC = spec_by_key("my_step")        # 1. 认领步骤元数据

        def _build_preview(self):            # 2. 左栏预览控件
            self.viewer = SomeViewer()
            return self.viewer

        def on_result(self, output, result): # 3. 产物怎么上屏
            self.viewer.set_images(...)

⚠️ **拼版页不继承它**（``desktop/modules/imposition/page.py``）：它的"源"是
**一批图片**而非一个源（要 ``collect_files`` 摊平），执行也是纯函数导出
而非 ``StepSpec.command``，外壳因此对不上。它继续直接继承
:class:`ModulePage`。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `idle_text() -> str` | — |
| `on_result(output: Path, result: dict) -> None` | 执行成功：把产物交给左栏（子类实现）。 |
| `on_failed(message: str) -> None` | 执行失败：给一句人话（状态行与日志已由控制区写过）。 |
| `step_job()` | 本页执行内核要跑的 job；默认 ``None`` ⇒ 让 ``StepControl`` 按 spec 造命令 job。 |
| `__init__(parent=None)` | 先把页头文案从 spec 落成实例属性，再建骨架。 |
| `source_summary(source) -> str` | 副标题里那一行 ``<源> → <输出>``；子类可加图片张数等信息。 |
| `source_images() -> list[Path]` | 源里的图片清单：源是文件就是它自己，是目录就取顶层（认本步后缀）。 |
| `shutdown_workers() -> None` | 收尾执行线程（壳层关窗口时会调到这里）。 |

##### `on_result(output: Path, result: dict) -> None`

执行成功：把产物交给左栏（子类实现）。

``output`` 是内核回传的产物路径——**目录还是文件取决于这一步**
（``StepSpec.artifact_is_file``：``print`` 回传 PDF 文件，其余回传目录）。
``result`` 是 job 在 worker 线程里攒下的少量数据（如导出张数）。

##### `step_job()`

本页执行内核要跑的 job；默认 ``None`` ⇒ 让 ``StepControl`` 按 spec 造命令 job。

需要**自定义执行逻辑**的页面覆盖它（如「检测版框」要注入复用、把逐页
检测换个入口）：返回值直接喂给 ``StepControl`` 的 ``job`` 参数。返回
``None`` 时行为与"没有这个钩子"**完全一致**，其它模块页零影响。

##### `__init__(parent=None)`

先把页头文案从 spec 落成实例属性，再建骨架。

⚠️ 必须在 ``super().__init__()`` **之前**赋值：``ModulePage.__init__``
构造期就会读 ``self.TITLE`` / ``self.SUBTITLE`` 去建页头，晚一步就
建出一张空标题的页头（而它之后不会再被重建）。实例属性遮蔽类属性，
所以各页面不必再各自写一遍 ``TITLE = _SPEC.title``。

##### `source_images() -> list[Path]`

源里的图片清单：源是文件就是它自己，是目录就取顶层（认本步后缀）。

⚠️ 只在"这一步的输入物本身就是图片"时有意义（rembg/print）；提取的
源是 PDF、检测的源是图片但不这么用，子类别硬调。

---

## `desktop.modules.detect.page`

源码：[`desktop/modules/detect/page/__init__.py`](../../desktop/modules/detect/page/__init__.py)

「检测版框」独立模块页：与任务流程无关，选一批图片直接检测内容框。

**复用共用组件**（``desktop/steps``）：页头下方横跨整幅的**大输入区**（拖图片 /
拖文件夹 / 点选），右栏是 :class:`StepControl`（输出目录 + 执行/中断），执行走
``StepKernel`` → ``functions.get_function("detect")``——与任务流程第二步是同一条
代码路径。

**和别的模块页最大的不同：这一步的产物不是文件，是坐标。**

``detect`` 默认不落盘（``--save`` 关着），框只经 ``page_boxes`` 结构化事件回来
（见 ``functions.detect.DetectFunction._report_boxes``）。所以：

1. 内核必须把**非 progress/log 的事件**原样透传上来（``StepKernel.event``，
   2026-10-02 补的通道）——改造前它只转进度和日志，这一步的结果到不了界面；
2. 本页把每页的框收在内存里（``self._boxes``，键 = 文件名去后缀），左栏用共享
   查看器把框画在图上，用户可直接**手绘 / 拖动 / 缩放手柄 / Delete** 修正；
3. 交付有两条路（用户 2026-10-03 定的）：
   - 「**导出标注图**」：把框画回原图写成 PNG，一眼能核对框对不对；
   - 「**导出坐标 JSON**」：写 ``<输出目录>/boxes.json``，格式与任务流程的
     ``tasks/<id>/boxes.json`` **逐字段一致**（``{stem: {boxes, origin,
     updated_at}}``），可直接当作下一步（或将来自定义流程里任意一步）的输入。

4. **整个「导出」分类随设置里「**启用YOLO标注**」开关显隐**（用户
   2026-11-17：分类要按 yolo 参数决定显隐；开关开着时导出区最底部是
   「**导出YOLO标注**」，用户 2026-10-16；2026-11-17 起不再挂在开发者模式下）：点它先弹窗填**名称**（父节点名 =
   文件名前缀）并选**导出目录**（按独立功能记住上次选的），确认后把全部页面
   导出成 YOLO 数据集切片 ``<导出目录>/<名称>/{images,labels}/<名称>-1.…``
   （类别顺序见 ``utils.box_geometry.YOLO_CLASS_NAMES``；无框页写空标签当负样本）。

⚠️ **槽位约定**（半幅 2 槽 ``[左, 右]``、整幅 1 槽 ``[整幅]``）的全部规则来自
``utils.box_geometry``（``page_box_slots_from_event`` 读事件、``half_slots`` 收
人工框），人工干预的**交互流**（切类型 / 整幅互斥确认 / 删框）在
``desktop.components.box_kinds.BoxKindEditor``（与任务流程第二步共用一份），
本页不自己数"还剩几个框"——按个数推类型会造成"删掉整幅框后右边的框自动变成
整幅"（用户 2026-09-29 报过的老问题）。

⚠️ **面板与任务流程第二步共用同一个** ``DetectPanel``（用户 2026-11-17：
「主任务节点功能发生变化，单任务要同步发生变化，将两套代码功能保持一致」）：
识别方式（自动识别/人工标注）、「自动使用上一个版框标注」、「选中框类型 /
删除选中框」全部来自共享面板——主任务面板一改，本页**自动**跟着变，不再各抄
一份控件。此前本页把整个面板藏了、自己手抄两个框类型控件，主任务 2026-11-16
加「识别版框模式」时这边就没同步上，正是那条要求的由来。

两种模式在本页的语义与任务流程一致：

- **自动识别**：主按钮「检测版框」跑 YOLO 出框，预览里可手改；
- **人工标注**：**不调 YOLO**——执行按钮隐藏（与详情页
  ``_sync_detect_mode_ui`` 同口径），逐页画框；勾选「自动使用上一个版框
  标注」时，切到还没有任何框的页会把上一页的框整份带过来（上一页有真框 +
  本页零框才带，判据与任务流程一致）。

交付（本页特有，任务流程没有）：「导出标注图」「导出坐标 JSON」与可选的
「导出YOLO标注」摆在与主任务相同的执行链之外，走 :meth:`StepControl.add_extra`
插在底部动作区（输出目录/执行/中断）**上方**。

2026-11-22 起按职责拆成子包：常量在 ``constants``，页面能力按「骨架/控件 /
回调与框类型 / 尺寸与画框 / 导出」分到各 ``mixin_*`` 子模块；本 ``__init``
只负责组装页面类并重导出既有名字（``from desktop.modules.detect.page import X``
保持不变）。

⚠️ 子模块之间只互相 import，不要反过来导入本包（会形成循环）。

### `class DetectModulePage(CoreMixin, ViewMixin, GeometryMixin, ExportMixin, StepModulePage, ThumbSourceMixin, ImageEditActionsMixin)`

检测版框模块页：拖入图片 → 检测内容框 → 图上修正 → 导出坐标 JSON。

---

## `desktop.modules.detect.page.constants`

源码：[`desktop/modules/detect/page/constants.py`](../../desktop/modules/detect/page/constants.py)

检测版框独立页的常量与步骤元数据（从原 ``page.py`` 拆出）。

### 模块常量

| 名称 | 值 |
| --- | --- |
| EXPORT_NAME | `"boxes.json"` |
| _EXPORT_ANNOTATED | `"annotated"` |
| _EXPORT_YOLO | `"yolo"` |
| _YOLO_EXPORT_DIR_KEY | `"yolo_export_dir"` |
| _YOLO_EXPORT_NAME_KEY | `"yolo_export_name"` |

---

## `desktop.modules.detect.page.mixin_core`

源码：[`desktop/modules/detect/page/mixin_core.py`](../../desktop/modules/detect/page/mixin_core.py)

检测版框独立页的骨架、左右两栏与识别方式（从原 ``page.py`` 拆出）。

### `class CoreMixin`

构造期骨架、预览/控制栏搭建、执行 job 与识别方式显隐。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(parent=None)` | 建骨架、共用步骤控件与内存中的框表。 |
| `step_job()` | 本页执行内核要跑的 job：走**共用逐页循环**（见 :func:`run_detect_pages`）。 |

##### `step_job()`

本页执行内核要跑的 job：走**共用逐页循环**（见 :func:`run_detect_pages`）。

为什么不沿用 ``StepControl`` 默认的命令 job（``CommandJob → CommandArgs
→ DetectFunction``）：本页要的是**逐页事件**（``page_boxes`` 把坐标
送回界面），默认命令 job 只转进度/日志；注入纯函数 job 后，本页与任务
流程第二步跑的是**同一份**批量检测实现。

---

## `desktop.modules.detect.page.mixin_export`

源码：[`desktop/modules/detect/page/mixin_export.py`](../../desktop/modules/detect/page/mixin_export.py)

检测版框独立页的导出线（坐标 JSON / 标注图 / YOLO，从原 ``page.py`` 拆出）。

### `class ExportMixin`

坐标 JSON、标注图与 YOLO 数据集的导出执行线与回调。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `export_boxes() -> None` | 把各页框坐标写成 ``<输出目录>/boxes.json``（与任务流程同格式）。 |
| `export_annotated_images() -> None` | 把框画回原图导出成 PNG：先选目录，**目录已存在就问是否覆盖**。 |
| `export_yolo_labels() -> None` | 导出 YOLO 数据集切片：先弹窗填**名称**与选**导出目录**（用户 2026-10-16）。 |
| `shutdown_workers() -> None` | 收尾：查看器自己的后台线程 + 两个执行线程（检测、导出标注图）。 |

##### `export_boxes() -> None`

把各页框坐标写成 ``<输出目录>/boxes.json``（与任务流程同格式）。

格式（``desktop/store/annotations.py`` 的 ``boxes.json``）::

    {"<页名去后缀>": {"boxes": [[x1,y1,x2,y2], ...],
                     "origin": "auto" | "manual",
                     "updated_at": <秒级时间戳>}}

用 ``desktop.store.json_io.write_json``（临时文件 + ``os.replace`` 原子
落盘）——与任务流程写这份文件走的是同一个 IO，不另写一套。

##### `export_annotated_images() -> None`

把框画回原图导出成 PNG：先选目录，**目录已存在就问是否覆盖**。

用户 2026-10-03 的原话是「导出的时候提示选择输出目录，如果输出目录
已经存在了，则提示是否覆盖」，所以这里**一定先弹目录选择**，再用
「目录已存在且非空」作为覆盖确认的条件：

- 目录不存在 → 直接写（没什么可覆盖的）；
- 目录存在但**空** → 直接写，不必为一个空目录打断用户；
- 目录存在且**有文件** → 弹确认，说清"会覆盖同名标注图"。

⚠️ 确认框里**不列文件名**：一屏几十页列出来反而看不过来，只说清
「同名覆盖、其余保留」——本模块只写自己的 ``<stem>.png``，绝不动
目录里别的文件（``export_annotated`` 没有任何删除逻辑）。

##### `export_yolo_labels() -> None`

导出 YOLO 数据集切片：先弹窗填**名称**与选**导出目录**（用户 2026-10-16）。

弹窗的两个默认值都取**上次记住的那一份**（独立任务页记在
``singletask/<独立功能>/yolo_export.json``，见
:func:`desktop.utils.files.singletask_yolo_export_path`）：同一批图分几次
导成不同前缀时要汇进同一个数据集根，重填重选纯属折腾。

**没记过时**：导出目录默认文档目录（``YoloExportPanel`` 自己兜底），
名称回落当前源的名（独立页没有任务号，源名就是"这一批图叫什么"的唯一
线索；任务流程那边默认的是任务号，见 ``DetectMixin._yolo_dataset_name``）。

⚠️ 导出的是**全部图片**（不止有框的页）：没有框的页照样复制图片 + 写
空标签当负样本（用户 2026-10-16：「写空标签当负样本」）。

---

## `desktop.modules.detect.page.mixin_geometry`

源码：[`desktop/modules/detect/page/mixin_geometry.py`](../../desktop/modules/detect/page/mixin_geometry.py)

检测版框独立页的尺寸、整本书判定与画框（从原 ``page.py`` 拆出）。

### `class GeometryMixin`

图片尺寸/页宽缓存、整本书形态判定与查看器画框。

---

## `desktop.modules.detect.page.mixin_view`

源码：[`desktop/modules/detect/page/mixin_view.py`](../../desktop/modules/detect/page/mixin_view.py)

检测版框独立页的源变化、事件回调与框类型交互（从原 ``page.py`` 拆出）。

### `class ViewMixin`

换源、逐页事件、结果回填与框类型人工干预。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `source_summary(source) -> str` | 在共用的 ``<源> → <输出>`` 之外，**补上待检测张数**。 |
| `edit_effect_note(path: Path) -> str` | 编辑器改了待检测的图片：框坐标以**图片原始像素**为基准。 |
| `on_result(out_dir: Path, _result: dict) -> None` | 检测跑完：重画当前页，并把「检出几页 / 几页无框」写到状态行。 |
| `box_viewer()` | — |
| `box_toast(kind: str, title: str, content: str) -> None` | — |
| `box_raw_slots(path_text: str) -> list` | — |
| `box_page_is_full(path_text: str) -> bool` | — |
| `box_image_size(path_text: str)` | — |
| `box_commit(path_text: str, slots: list, select_box=None, side='keep') -> None` | 落库 + 重画；``side`` 按需写入/清除这页的人工左右指定。 |
| `box_page_half_candidate(path_text: str) -> bool` | 这页是否**够「半幅」**（只有一个横跨整页的框）——为真时 |
| `box_confirm(title: str, body: str, yes_text: str, cancel_text: str) -> bool` | — |
| `box_resync_kind(_index: int) -> None` | 按现值回填类型控件高亮（类型操作结束后必调，别停在假位置）。 |
| `box_current_path_text() -> str` | — |
| `can_edit_delete_selected() -> bool` | 「编辑 → 删除选中」：本页的“选中”指**版框**（用户 2026-11-01 定）。 |
| `edit_delete_selected() -> None` | — |

##### `edit_effect_note(path: Path) -> str`

编辑器改了待检测的图片：框坐标以**图片原始像素**为基准。

改了尺寸就必须重跑检测（旧框还按旧图的坐标系画，会整体偏移）；只改
像素不改尺寸时旧框仍然对得上，所以提示里区分这两种情况而不是一律要求
重跑。

##### `on_result(out_dir: Path, _result: dict) -> None`

检测跑完：重画当前页，并把「检出几页 / 几页无框」写到状态行。

``out_dir`` 是输出目录（``detect`` 默认不落盘，这里只是共用控件回传的
那个路径），导出按钮会用到它。

##### `box_commit(path_text: str, slots: list, select_box=None, side='keep') -> None`

落库 + 重画；``side`` 按需写入/清除这页的人工左右指定。

⚠️ **先写 side、再上屏**（同任务流程那份）：``_store_slots`` →
``_apply_boxes`` 要读 ``_sides`` 决定标签与面板高亮。先上屏后写的话
第一次点击读到的还是旧值 ⇒ 界面不动、得点第二次（用户 2026-10-17 报）。

##### `box_page_half_candidate(path_text: str) -> bool`

这页是否**够「半幅」**（只有一个横跨整页的框）——为真时
左/右可由用户指定（中心压在中线上，位置判定没意义）。

⚠️ 页级判据（用户 2026-10-23，任务 0004）：不要求整本书是单栏书。

##### `can_edit_delete_selected() -> bool`

「编辑 → 删除选中」：本页的“选中”指**版框**（用户 2026-11-01 定）。

与右栏「删除选中框」同一判据（``delete_box`` 只在有选中框时启用），
不把整页删除混进来——本页源是用户图片清单，删页是另一套语义。

---

## `desktop.modules.extract.page`

源码：[`desktop/modules/extract/page.py`](../../desktop/modules/extract/page.py)

「图片提取」独立模块页。

**复用共用组件**：页头下方是横跨整幅的**大输入区**
（:class:`~desktop.steps.source_zone.SourceZone`：拖 PDF、点选），右栏是
:class:`~desktop.steps.control.StepControl`（参数 + 输出目录 + 执行/中断），
执行走 :class:`~desktop.steps.kernel.StepKernel` →
``functions.get_function("extract")``——与 CLI 同一条代码路径，本页不再
自己写 worker 线程；这些外设全部由 :class:`StepModulePage` 收口。

**左栏是「缩略图条 + 右侧大图」一种形态走到底**（用户 2026-10-03）：

- **未提取**：选完 PDF 立刻把每页渲成缩略图（缓存在
  ``~/Documents/gujitools/singletask/extract/thumbnails/<书>/``），左栏按「第 N 页」
  列出，点哪页右侧就按需渲那一页的**高清**大图；
- **提取完成**：清单换成输出目录里的**提取出的图片**，直接看结果。

⚠️ 此前这里是个**上下分栏**（上半 PDF 预览 + 下半提取结果），两个控件各带一套
缩略图条与线程。现在只剩一个 :class:`ImageViewerWidget`——「所有独立任务左侧
都是缩略图」这条要求在本页就落在这一个控件上。

⚠️ **产物位置不动**：输出目录仍默认在源 PDF 旁边
（:meth:`desktop.steps.spec.StepSpec.default_output`）。singletask 下面**只放
缩略图缓存**，不放产物（用户 2026-10-03 明确「生成目录按照原先的」）。

### `class ExtractModulePage(StepModulePage, ThumbSourceMixin, ImageEditActionsMixin)`

图片提取模块页：选 PDF → 看页缩略图 → 调参数 → 执行 → 看提取结果。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `edit_effect_note(path: Path) -> str` | 编辑器改了提取出来的图片：**这张图本身就是这一步的产物**。 |
| `on_result(out_root: Path, _result: dict) -> None` | 成功：清单换成输出目录里的图片（**从此左栏就是提取结果**）。 |
| `write_thumb_map(images: list[Path]) -> Path \| None` | 把「序号 ↔ 产物」的映射落成 ``map.json``（用户 2026-10-04）。 |
| `shutdown_workers() -> None` | 收尾查看器自己的后台线程（页缩略图 pass / 大图渲染）。 |

##### `edit_effect_note(path: Path) -> str`

编辑器改了提取出来的图片：**这张图本身就是这一步的产物**。

未提取时左栏列的是 PDF 的页缩略图（虚拟页，没有可回写的文件，右键
不提供「编辑图片」），所以能走到这里的只有产物图。

##### `on_result(out_root: Path, _result: dict) -> None`

成功：清单换成输出目录里的图片（**从此左栏就是提取结果**）。

``show_images`` 内部会经 ``set_images`` 退出 PDF 页模式
（见 :meth:`ImageViewerWidget.set_images` 的注释）——不退出的话点哪页
都会回到 PDF 的同一页。

##### `write_thumb_map(images: list[Path]) -> Path | None`

把「序号 ↔ 产物」的映射落成 ``map.json``（用户 2026-10-04）。

用户原话：「如果没有提取之前，可以写一个映射图，原始名称跟序号的映射
不就行了」。

⚠️ 但真正的映射是**恒等**的，不必凭空造表：``utils/pdf_extract.py``
的落盘名恒为 ``f"{page_idx + 1}.{ext}"``（``:254`` 与 ``:317``），序号 N
就是 PDF 第 N 页。所以这张表只记**有信息量的那一半**——
``{"book":…, "seq": N, "name": "1.jpg"}`` 的清单：哪个序号**真的产出了**、
叫什么。失败页不产出文件（``_report_batch`` 里失败页不进 done），表里
自然缺号，左栏也不会出现"有缩略图却没产物"的幽灵条目。

⚠️ 写失败（权限/磁盘满）**不打断流程**：映射表是辅助产物，缺了只是
少一份对照，界面照常用。绝不因为写表失败让整个提取显示成失败。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `collect_result_images(out_root: str \| Path) -> list[Path]` | 收集提取产物图片，**同名只保留一份**。 |

#### `collect_result_images(out_root: str | Path) -> list[Path]`

收集提取产物图片，**同名只保留一份**。

⚠️ 为什么要去重（用户 2026-10-03 报）：``rglob("*")`` 会把
``<输出>/1.jpg``（单 PDF 时的平铺产物）**和**
``<输出>/<PDF名>/images/1.jpg``（命令自己的嵌套布局残留）一起收进来，
同一个 PDF 跑两遍就会留下两套 ⇒ 预览里**每页出现两次**（截图里两个
``1.jpg``），用户以为程序重复处理了。

规则：**顶层优先，其次按路径排序取第一个**。顶层就是"应该在那儿"的位置
（平铺的产物），嵌套里的是残留；同名冲突时不覆盖、不删除——**只影响
预览显示**，产物原样留给用户。

---

## `desktop.modules.imposition.page`

源码：[`desktop/modules/imposition/page/__init__.py`](../../desktop/modules/imposition/page/__init__.py)

「拼图」独立模块页（= 图片拼版）。

**复用共用组件**：

- 输入：:class:`~desktop.steps.source_zone.SourceZone`——页头下方横跨整幅的
  **大输入区**（拖一批图片、拖一个图片文件夹、或点选），与"图片提取 / 去底色"
  是同一块控件；
- 执行：:class:`~desktop.steps.kernel.StepKernel` + ``CallableJob``——
  拼版不是 CLI 命令，所以走"纯函数 job"这条路（内核同样只认"输出目录"）；
- 界面：``ImpositionViewWidget``（左页清单 + 右拖拽画布）、
  ``ImpositionPanel``（右侧控制面板）、``ImpositionPickerDialog``（选图弹窗）；
- 规则：``desktop.services.imposition`` 是**纯函数模块**（无 Qt），版面默认
  摆放、自动拼版、合成紧裁全部直接用；
- 元数据：``desktop/steps/spec.py`` 的 imposition 条目（标题/副标题/过滤串/
  后缀/输出名）。

**独立**：不依赖任务目录、不依赖 ``TaskDetailPage`` 的拼版控制器。用户选了
一批图片作为「源清单」，模块自己维护一份 ``doc``（内存 + 可导出），
点「导出成品」把每页合成为**白底** PNG（2026-10-13 用户：singletask 导出的
就是交付物；2026-12-16 起任务流程的 ``stages/imposition`` 也统一写白底）。

**与去底色独立页的衔接**（2026-10-13 用户）：源图来自带
``guji_singletask_rembg`` 标记的导出目录时（``services.rembg_export``），
先把白底图转成**透明底副本**（singletask 缓存区，原图不动）再拼版；
没有标记的目录/散图原样直用。

⚠️ 与任务流程的差别（有意为之）：任务流程里拼版的产物供第四步 PDF排版使用，
且「启用开关」决定取图来源；单文件模式下没有下游，所以这里把面板里的
「启用开关」隐掉，只留版面操作与导出。

**面板能力与任务流程对齐**（2026-10-13 用户）：单图页「新增图片」
（append 弹窗挑 1 张并进当前页，``append_item_to_page`` 摆放）、
「删除选中图片」（选中才出现；本页最后一张删除前先确认）、整体旋转/
选中图旋转（停手 250ms 统一提交）——语义逐条与任务流程的拼版步骤一致。

2026-11-22 起按职责拆成子包：常量/落点在 ``constants`` / ``paths``，
页面能力按「选源 / 页面操作 / 版面 / 预览 / 缩略图 / 界面 / 导出」分到
各 ``mixin_*`` 子模块；本 ``__init`` 只负责组装页面类并重导出既有名字
（``from desktop.modules.imposition.page import X`` 保持不变）。

⚠️ 子模块之间只互相 import，不要反过来导入本包（会形成循环）。

### `class ImpositionModulePage(SourcesMixin, PagesMixin, LayoutMixin, PreviewMixin, ThumbsMixin, UiMixin, ExportMixin, ModulePage)`

拼图模块页：选图 → 自动/手动拼版 → 调整版面 → 导出成品。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(parent=None)` | 先建骨架，再补「选图 / 自动拼版 / 导出」这条操作链。 |

---

## `desktop.modules.imposition.page.constants`

源码：[`desktop/modules/imposition/page/constants.py`](../../desktop/modules/imposition/page/constants.py)

独立拼图页的常量与步骤元数据（从原 ``page.py`` 拆出）。

### 模块常量

| 名称 | 值 |
| --- | --- |
| EDITED_DIRNAME | `"edited"` |
| UPLOAD_DIRNAME | `"inserted"` |
| THUMB_REFRESH_DEBOUNCE_MS | `2000` |
| EDIT_COMMIT_DEBOUNCE_MS | `250` |

---

## `desktop.modules.imposition.page.mixin_export`

源码：[`desktop/modules/imposition/page/mixin_export.py`](../../desktop/modules/imposition/page/mixin_export.py)

独立拼图页的导出执行线与页面刷新/收尾（从原 ``page.py`` 拆出）。

### `class ExportMixin`

导出 job、进度/结果回调、视图刷新与离开/收尾。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `release_buffers() -> None` | 离开本页：画布两张大图 + 左列缩略图 + 缩略图实体管理者的内存位图。 |
| `restore_buffers() -> None` | 回来：按磁盘上的文档整条重灌（画布 + 左列缩略图 + 面板状态）。 |
| `shutdown_workers() -> None` | 关闭页面前中止并等待导出线程。 |

##### `release_buffers() -> None`

离开本页：画布两张大图 + 左列缩略图 + 缩略图实体管理者的内存位图。

基类只清 ``view`` 自己那份（画布与左列条目），这里再补管理者那张
``_pix`` 表——它挂在**页面**上，不在 view 里。

---

## `desktop.modules.imposition.page.mixin_layout`

源码：[`desktop/modules/imposition/page/mixin_layout.py`](../../desktop/modules/imposition/page/mixin_layout.py)

独立拼图页的版面改动、旋转提交与面板回填（从原 ``page.py`` 拆出）。

### `class LayoutMixin`

画布版面写回、缩略图脏页、旋转防抖与面板状态同步。

---

## `desktop.modules.imposition.page.mixin_pages`

源码：[`desktop/modules/imposition/page/mixin_pages.py`](../../desktop/modules/imposition/page/mixin_pages.py)

独立拼图页的页面增删/排序/插入操作（从原 ``page.py`` 拆出）。

### `class PagesMixin`

「选择拼版」弹窗、自动拼版、增删/排序/插入页与清空。

---

## `desktop.modules.imposition.page.mixin_preview`

源码：[`desktop/modules/imposition/page/mixin_preview.py`](../../desktop/modules/imposition/page/mixin_preview.py)

独立拼图页的预览弹窗与编辑生效链（从原 ``page.py`` 拆出）。

### `class PreviewMixin`

双击/右键预览、整页编辑与编辑回写后的刷新链。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `close_zoom_dialog() -> None` | 关掉预览弹窗（内容失效时调：换源 / 清空）。 |

---

## `desktop.modules.imposition.page.mixin_sources`

源码：[`desktop/modules/imposition/page/mixin_sources.py`](../../desktop/modules/imposition/page/mixin_sources.py)

独立拼图页的输入区与选源链路（从原 ``page.py`` 拆出）。

### `class SourcesMixin`

大输入区、选源、去底色导出目录衔接与清空输入。

---

## `desktop.modules.imposition.page.mixin_thumbs`

源码：[`desktop/modules/imposition/page/mixin_thumbs.py`](../../desktop/modules/imposition/page/mixin_thumbs.py)

独立拼图页的左列缩略图实体管理（从原 ``page.py`` 拆出）。

### `class ThumbsMixin`

左列可见窗口、缩略图实体生成与失效。

---

## `desktop.modules.imposition.page.mixin_ui`

源码：[`desktop/modules/imposition/page/mixin_ui.py`](../../desktop/modules/imposition/page/mixin_ui.py)

独立拼图页的预览区/控制列搭建与编辑菜单（从原 ``page.py`` 拆出）。

### `class UiMixin`

左右两栏控件搭建与「编辑」菜单入口。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `can_edit_delete_selected() -> bool` | 「编辑 → 删除选中」：左列**勾选**的拼版页可批量删除（与悬浮框同判据）。 |
| `edit_delete_selected() -> None` | 走左列悬浮框「批量删除」同一条实现（含确认弹窗与落盘）。 |
| `can_edit_insert_images() -> bool` | 「编辑 → 插入图片」：点「＋ 选择拼版」的同一入口（候选池含已删除图）。 |
| `edit_insert_images() -> None` | — |

---

## `desktop.modules.imposition.page.paths`

源码：[`desktop/modules/imposition/page/paths.py`](../../desktop/modules/imposition/page/paths.py)

独立拼图页的目录落点与页面覆盖清单（从原 ``page.py`` 拆出）。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `uploaded_page_dir() -> Path` | 「上传图片」在独立拼图页里的复制落点（**缓存**，与任务流程的 |
| `edited_page_dir() -> Path` | 手工修饰过的整页组合的存放目录（**缓存**，不是产物）。 |

#### `uploaded_page_dir() -> Path`

「上传图片」在独立拼图页里的复制落点（**缓存**，与任务流程的
``tasks/<任务号>/inserted/`` 对应）。

⚠️ 上传的图**必须复制一份**再进版面：源文件放在桌面/下载里，用户随手
挪走或删掉，拼版就再也合不出来（导出时 ``_open_rgba`` 直接抛错）。复制
进 singletask 缓存区意味着它会跟着"清空输入"一起被丢弃——那正是我们要的
语义（这批图只属于这一次拼版）。

#### `edited_page_dir() -> Path`

手工修饰过的整页组合的存放目录（**缓存**，不是产物）。

「编辑整页组合」在独立拼图页里没有现成的落点：成品是点「导出成品」那一刻
才写进用户选的目录的。所以手改的那张先存在 singletask 下（用户 2026-10-03
定的独立任务缓存区），导出时再盖到对应成品上——输出目录归用户，程序只往
里写最终成品。

⚠️ 目录名走 ``spec.disk_key()``（= ``imposition``）而不是标题：这里存着
用户手改过的版面图，标题一改就再也读不到（"明明改过版面，重新打开又变回
原样"）。见 :meth:`desktop.steps.spec.StepSpec.disk_key`。

---

## `desktop.modules.print.page`

源码：[`desktop/modules/print/page.py`](../../desktop/modules/print/page.py)

独立模块「PDF排版」：与任务流程无关，选一批成品图直接合成 PDF。

**复用共用组件**：页头下方横跨整幅的**大输入区**（拖图片文件夹 / 拖一批图片 /
点选），右栏是 :class:`~desktop.steps.control.StepControl`（打印参数 + 输出目录 +
执行/中断），执行走 :class:`~desktop.steps.kernel.StepKernel` →
``functions.get_function("print")``——与任务流程第四步是同一条代码路径（连参数
面板都是同一个 ``PrintPanel``）。外设由 :class:`StepModulePage` 收口。

⚠️ **改参数即看单页效果**（用户 2026-11-21）：用户调纸张/边距/标题/页码
时，左栏**当前这张图**会立刻按新参数重排成"打印效果"（与任务流程第四步的
效果预览同一条合成链 ``PreviewWorker(print_spec=...)``），不必先点「生成PDF」。
合成只在内存里做，一个文件都不写。

⚠️ **与任务流程第四步的有意差别：页序。** 流程里页序 = 第四步列表里用户手动排的
那份清单（``functions/print`` 的 ``files`` 参数）。独立页面按用户 2026-10-02 的
选择**不提供手动排序**——页序就是文件名顺序
（``utils.sort_utils.natural_sort_key``，与 CLI 直跑 ``guji run print <目录>``
一致）。要调页序，先用「拼图」模块把版面排好再拖过来。

⚠️ **产物形态与别的模块不同**：``print`` 产出的是**一个 PDF 文件**，不是一目录
图片。所以 ``StepSpec.artifact_is_file=True``——执行内核**不会**把
``function.outpath`` 覆盖成输出目录（那样会拿目录当文件路径写），并且把**真正的
PDF 路径**回传给 ``on_result``；本页据此把左栏切到「产物 PDF 的页缩略图」。

⚠️ **左栏前后两个形态**（用户 2026-10-03：「所有独立任务左侧都是缩略图」）：

- **未生成**：左侧是**待打印图片**的缩略图（缓存在 ``singletask/print/``），
  选完源就能翻看要合进去的是哪几张；
- **生成后**：左侧换成**产物 PDF 的页缩略图**，看成品。

两种形态共用同一个 :class:`~desktop.components.viewers.ImageViewerWidget`——
它既能显示一批图片，也能把一本 PDF 的页当"图片"列出来（``set_pdf_source``）。

### 模块常量

| 名称 | 值 |
| --- | --- |
| LIVE_DEBOUNCE_MS | `250` |

### `class PrintModulePage(StepModulePage, ThumbSourceMixin, ImageEditActionsMixin)`

PDF排版模块页：拖入成品图（一批或一个文件夹）→ 调版面 → 合成 PDF。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `source_summary(source) -> str` | 在共用的 ``<源> → <输出>`` 之外，**补上待合成张数**。 |
| `edit_effect_note(path: Path) -> str` | 编辑器改了待打印图：那张图就是最终进 PDF 的那张。 |
| `on_result(pdf: Path, _result: dict) -> None` | 成功：``pdf`` 是**PDF 文件路径**（见 ``StepSpec.artifact_is_file``）。 |
| `shutdown_workers() -> None` | 收尾左栏自己的后台线程（缩略图缓存 / 大图渲染）+ 共用控件的执行线程。 |

##### `edit_effect_note(path: Path) -> str`

编辑器改了待打印图：那张图就是最终进 PDF 的那张。

⚠️ 生成完成之后左栏切成了**产物 PDF 的页缩略图**——矢量页没有可回写
的图片文件，右键不提供「编辑图片」，所以能走到这里的都是待打印图。

##### `on_result(pdf: Path, _result: dict) -> None`

成功：``pdf`` 是**PDF 文件路径**（见 ``StepSpec.artifact_is_file``）。

左栏从「待打印图片」切到「产物 PDF 的页缩略图」——页缩略图缓存在
``singletask/print/thumbnails/<产物>/``，所以第二次看同一个成品
是秒开。

---

## `desktop.modules.rembg.live`

源码：[`desktop/modules/rembg/live.py`](../../desktop/modules/rembg/live.py)

独立「去底色」页的**单页实时调整**：改参数 → 当前这张图立刻重算并上屏。

为什么独立页此前没有这个能力（用户 2026-11-21 提出）：

任务流程第三步有 :class:`~desktop.pages.taskdetail.rembg_live.RembgLiveMixin`，
它把单页结果写到**有任务号才说得清**的落点（本步还没执行过 → 草稿
``tasks/<任务号>/preview/rembg[~节点]/``；执行过 → 直接覆盖正式成品）。独立
功能页没有任务，于是这条链整条空着：用户调阈值偏移必须点「开始去底色」跑完整
批，才看得到效果。

本模块把同一件事接到独立页上，差别只有**草稿落在哪**：

- 任务流程：``tasks/<任务号>/preview/rembg[~节点]/``（还没执行过时；执行过之后
  单页结果直接更新正式成品，见 ``pages/taskdetail/rembg_live.py``）；
- 独立页：``singletask/<独立功能>/preview/<源名-指纹>/``（随换源丢弃）。

两条线共用同一份计算与口径：

- 算法：``services/rembg_live.render_page``（与正式阶段同源）；
- 参数键：``services/rembg_live.REMBG_PREVIEW_PARAM_KEYS``（唯一一份）。

⚠️ **独立页是"没任务"的形态，草稿绝不能写进产物输出目录**：用户点「开始
去底色」之前，那些图还不该出现在产物里（否则"没执行却已经有结果"）。草稿目录
只服务预览控件（``RembgPreviewWidget`` 的 ``preview_dir``）。

⚠️ 触发闸：只有**用户改过参数**（``panels/base.py::param_edited``）之后才给
翻页/切图补算。没改参数时行为与改造前完全一致（显示上次执行结果 / 原图），
不会因为"翻了一下页"就凭空多算一张、也不会让用户误以为已经执行过。

### 模块常量

| 名称 | 值 |
| --- | --- |
| LIVE_DEBOUNCE_MS | `300` |
| LIVE_SWITCH_DEBOUNCE_MS | `80` |
| LIVE_JOB_TIMEOUT_MS | `20000` |

### `class RembgModuleLiveMixin`

依赖宿主（``RembgModulePage``）提供：

``control`` / ``viewer`` / ``log`` / ``SPEC`` / ``source_images()`` /
``run_worker()`` / ``shutdown_workers()``。

---

## `desktop.modules.rembg.page`

源码：[`desktop/modules/rembg/page.py`](../../desktop/modules/rembg/page.py)

「去底色」独立模块页。

**复用共用组件**：页头下方是横跨整幅的**大输入区**（拖图片、拖整个文件夹、
点选），右栏是 :class:`~desktop.steps.control.StepControl`（参数 + 输出目录 +
执行/中断），执行走 :class:`~desktop.steps.kernel.StepKernel` →
``functions.get_function("rembg")``——与任务流程第三步是同一条代码路径。
这些外设由 :class:`StepModulePage` 收口，本页只补两件事：左栏用哪个预览
控件、产物怎么上屏（附带的"副标题带图片张数"由 ``source_summary`` 覆盖）。

**独立**：不需要任务、不需要检测框——用户拖入**一整个图片文件夹**（批量）或
**单张图片**，结果用原图/结果对比控件（``RembgPreviewWidget``）看。

⚠️ 2026-10-22 起，**任务流程里的去底色也是整图去底色了**（area/border 已从
这一步移除，按框裁图归「检测版框」的提交）。所以本独立页与任务流程第三步
现在是**同一件事**：拖图 → 调去底参数 → 出整图去底结果，没有任何裁剪分支。

### 模块常量

| 名称 | 值 |
| --- | --- |
| _WARM_THUMB_LIMIT | `60` |

### `class RembgModulePage(StepModulePage, RembgModuleLiveMixin, ThumbSourceMixin, ImageEditActionsMixin)`

去底色模块页：拖入图片（单张或文件夹）→ 调参数 → 批量去底 → 对比看结果。

⚠️ **调参数即看效果**（用户 2026-11-21）：用户改了算法/偏移/印章等参数后，
当前这张图会立刻按新参数重算并上屏（``RembgModuleLiveMixin``），不必先点
「开始去底色」跑完整批。算出来的只进**草稿目录**
（``singletask/rembg/preview/<源>/``），产物输出目录仍然只在真正执行时才写。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(parent=None)` | — |
| `source_summary(source) -> str` | 在共用的 ``<源> → <输出>`` 之外，**补上图片张数**。 |
| `edit_effect_note(path: Path) -> str` | 编辑器改了图：**改的是源图还是去底色结果**，生效方式不一样。 |
| `on_result(out_dir: Path, _result: dict) -> None` | 成功：把「原图 → 结果」两组图塞进对比控件。 |
| `shutdown_workers() -> None` | 收尾查看器自己的后台线程（缩略图缓存 / 大图渲染）+ 执行线程。 |

##### `edit_effect_note(path: Path) -> str`

编辑器改了图：**改的是源图还是去底色结果**，生效方式不一样。

- 源图（左栏「原图」形态）→ 结果还是按旧图算的，重跑一次才用上；
- 结果文件（「去底色结果」形态）→ 它自己就是这一步的产物，下游
  （PDF排版）读的就是它。

##### `shutdown_workers() -> None`

收尾查看器自己的后台线程（缩略图缓存 / 大图渲染）+ 执行线程。

与 extract / detect / print 三页一致：查看器是独立于页面外壳的
``WorkerHost``，不给它收尾，退出时那些线程还在跑。

---

## `desktop.modules.thumb_source`

源码：[`desktop/modules/thumb_source.py`](../../desktop/modules/thumb_source.py)

独立任务页左栏的**缩略图源**：把「当前源的缩略图」统一喂给查看器。

用户 2026-10-03 的要求：「**所有独立任务左侧显示的都是缩略图**」。此前五个
独立任务页各写各的：图片提取页自己拿 ``PdfViewerWidget`` 渲 PDF 页缩略图，
detect/rembg/print 直接把**原图**塞进查看器（缩略图条每次现解码），
拼图页压根没有缩略图条。

本模块把这件事收成**一个混入**，各页只回答两个问题：

1. **源是什么** → :meth:`ThumbSourceMixin.show_pdf` 或 :meth:`show_images`；
2. **源换了/结果出来了** → 再调一次即可（同一个查看器，不重建控件）。

⚠️ **只管缩略图，不管右侧大图**：大图仍是各查看器自己的事（extract 未提取时
要从 PDF 按需渲高清页，见 :class:`~desktop.components.viewers.ImageViewerWidget`
的 ``page_renderer``）。这一层刻意不做「一个万能预览控件」——检测框编辑、
去底色对比、拼版画布三类左栏差异极大，硬合并只会得到一个谁都不合身的控件。

⚠️ **只写缓存，不碰产物**：输出目录仍由
:meth:`desktop.steps.spec.StepSpec.default_output` 决定。

### `class ThumbSourceMixin`

让一个「持有 :class:`ImageViewerWidget` 的宿主」按源类型接上缩略图缓存。

使用前提：宿主自身是 :class:`~desktop.workers.WorkerHost`（所有模块页都是，
``ModulePage`` 已 ``_init_worker_host()``），且有 ``self.SPEC`` 与
``self.viewer``。

用法::

    class MyPage(StepModulePage, ThumbSourceMixin): ...
    # _on_source_changed 里：
    self.show_source(source)          # PDF 给路径，图片/目录给清单
    # 跑完之后：
    self.show_images(collect_result_images(out))

#### 方法

| 方法 | 说明 |
| --- | --- |
| `show_source(source, paths=None) -> None` | 按源的类型接上左栏缩略图。 |
| `show_pdf(pdf: Path \| str, numbered: bool=False) -> None` | 源是 PDF：渲页缩略图并交给查看器（大图按需渲高清页）。 |
| `show_images(images) -> None` | 源是一批图片：清单进查看器，缩略图走 singletask 缓存。 |
| `edit_effect_note(path: Path) -> str` | 编辑后日志里那句「**什么时候生效**」；各步骤按自己的下游覆盖。 |

##### `show_source(source, paths=None) -> None`

按源的类型接上左栏缩略图。

``source`` 是这一步归一化后的源（``Path`` 或 ``None``）；``paths``
给了就按图片清单处理（detect/rembg/print/拼图这类「源是一批图」的步骤
直接把清单传进来，省得各页再各自判断一遍）。

- 源是 **PDF / DjVu** → 渲页缩略图到
  ``singletask/<独立功能>/thumbnails/<书>/``，条目标签「第 N 页」，
  大图由查看器按需渲高清页；
- 源是**图片或目录** → 用 ``spec.listing`` 取清单，每张渲一张缓存小图；
  是否将标签显示为页码由查看器配置决定。

##### `show_pdf(pdf: Path | str, numbered: bool=False) -> None`

源是 PDF：渲页缩略图并交给查看器（大图按需渲高清页）。

⚠️ 缓存目录**必须带书**（:func:`singletask_thumbnails_dir` 的第二个
参数）：缩略图文件名是页号（``0001.jpg``…），共用目录会让 A 书第 1 页
被当成 B 书第 1 页的命中缓存 ⇒ 翻出别本书的内容。

``numbered=True``（**extract 专用**，用户 2026-10-04「只保留一份、
按序号处理」）：落到 ``thumbnails/<书>/<边长>/NNNN.jpg``——多一层
``<边长>/``，让**提取后按产物重渲写的是同一批文件**，从而全步骤只有
一份缩略图。print 页渲的是它自己的产物 PDF，与提取序号无关，仍走
旧路径（``numbered=False``）。

##### `show_images(images) -> None`

源是一批图片：清单进查看器，缩略图走 singletask 缓存。

清单**仍然是真实图片路径**（不是缓存路径）：右侧大图、检测框按
``Path(path).stem`` 取键、放大弹窗的编辑回写，全都指着真实文件。
缓存只喂左侧缩略图条（查看器的 ``thumb_provider``）。

⚠️ ``NUMBERED_THUMBS`` 的步骤（extract）走**序号口径**：缓存名是
``0001.jpg`` 而非图键，于是「未提取时的 PDF 页渲染」与「提取后的产物
重渲」落在**同一批文件**上——全步骤只有一份缩略图（用户 2026-10-04）。
序号取自产物文件名的数字部分（``pdf_extract`` 落盘名恒为
``f"{page_idx+1}.{ext}"``，见 ``utils/pdf_extract.py:254/317``），
取不到就退回落回图键命名，绝不猜。

##### `edit_effect_note(path: Path) -> str`

编辑后日志里那句「**什么时候生效**」；各步骤按自己的下游覆盖。

默认按"本步骤的源图被改了"写——重新执行本步骤就会读新图。产物形态
不同的步骤（提取的结果图、去底色的结果文件）各自覆盖成准确的说法。

---

## `desktop.pages.createtask.page`

源码：[`desktop/pages/createtask/page.py`](../../desktop/pages/createtask/page.py)

**创建任务**二级页面（用户 2026-10-06：不再弹窗，改成进入页面）。

## 为什么要改成页面

原来是 :class:`~desktop.components.create_task_dialog.CreateTaskDialog`
——一个**模态弹窗**。用户在同一轮里连着提了三件事：改页面、流程编辑别再
弹第二层、详情页也能随时编辑流程。既然「创建任务」已经是一级动作，就该给
它一个**页面**，而不是一个盖在列表上的对话框（弹窗有三个老毛病：盖住下面
的列表、关不掉、里面再套一层）。

## 页面长什么样

页面**沿用面板原样**（同一套控件与顺序，用户的"页面跟现在的一样"），顶部多
**「任务类型」行**（常规任务 / 聚合任务）与**「任务名称」行**，两者都是
**所有类型共用**的；再往下才是各类型自己的内容（用户 2026-11-17 定顺序）::

    [← 创建任务]
    任务类型  ☑ 常规任务   ☐ 聚合任务        ← CheckBoxGroup（复选框外观、单选）
    任务名称  [ 一本古籍            ]
    留空则使用默认名「任务#0007」；…
    ┌ 常规任务：CreateTaskPanel ──────────────┐
    │ （选 PDF + 流程编辑器 + 取消/创建任务）    │
    └─────────────────────────────────────────┘
    ┌ 聚合任务：AggregateCreatePanel ──────────┐
    │ （选子任务 + 排序 + 起始节点 + 流程编辑器） │  ← desktop/components/
    └─────────────────────────────────────────┘    aggregate_create_panel.py

⚠️ **任务类型为什么是复选框而不是胶囊**（用户 2026-11-17）：胶囊像"视图切换"，
读不出"这是一类任务、后面还能再加"；复选框样式点明"可以多选其一"，而这里是
**单选**（:class:`~desktop.ui.check_group.CheckBoxGroup`：勾一个别的自动灭，
点掉当前那个不生效）。类型清单见 ``TASK_TYPES``——加新类型只加一项 + 加一个
面板进 ``_stack``。

「常规任务」的「流程编辑器」**默认就摆在本页里**
（:class:`CreateTaskPanel` 内嵌 ``BpmnEditorPanel``，恒在、恒可编辑）——
用户 2026-11-17：不再通过点「编辑流程」触发。

## 成员「详情」＝弹窗，不是跳转（用户 2026-11-17）

聚合任务成员表格里的「详情」原来由壳层切成该子任务的详情页——创建到一半的
表单就没了。现在改成本页自己开一个**非模态预览窗**
（:meth:`CreateTaskPage.open_member_preview` →
:class:`desktop.pages.taskdetail.preview.TaskPreviewDialog`）：窗口宽、直接复用
真的详情页、``show()`` 而不是 ``exec()``（不挡本页操作，也不会出系统提示音）。
同一任务只开一个窗；离开本页/``reset()`` 时一起关。

## 任务名称（用户 2026-10-06）

**非必需、可随时修改**，回落是**两级**：

- 用户填了 ⇒ 用填的；
- 留空 ＋ 选了 PDF ⇒ 用**文件名**（选完 PDF 还会自动填进框里，省一次输入）；
- 留空 ＋ 没选 PDF ⇒ 用默认名「**任务#XXXX**」，XXXX 是任务序号。

⚠️ 默认名里的序号在**落库那一刻**由 ``TaskStore.create_task`` 用**实际分配
到的**任务号现算（``store.default_task_name()`` 给的只是占位提示）——占号是
原子的、可能被顺延，用预测值会让「任务#0008」落在 0009 号任务上。

建完任务后在**详情页页头**也能随时改名（``store.rename_task``，空名同样走
上面那两级回落）。

## PDF 非必需（用户 2026-10-06）

「PDF 输入不是必须的」「创建任务按钮不必等上传 pdf 才可以点」——所以：

- :meth:`CreateTaskPanel.can_submit` **恒为 True**，按钮不因"还没挑文件"而灰；
- 没选 PDF 时第一个参数传空串，列表页建一个**空壳任务**（``source_path``
  存空串），详情页显示「尚未选择 PDF」并提供补选入口
  （``store.set_task_source``）——**不是**弹「PDF 缺失」错误框，那是"文件
  丢了"，与"还没选"是两回事。

## 它不做什么

不负责指纹计算、查重确认、预热详情页——那些都在任务列表页的既有链路里
（``_start_import``）。本页只**收集输入**并把结果 emit 出去，由列表页走
原来的流程（逻辑一字未改），建完直接 ``open_detail`` 进详情。

### 模块常量

| 名称 | 值 |
| --- | --- |
| ROUTE_CREATE | `"create"` |
| TAB_TASK | `"task"` |
| TAB_AGGREGATE | `"aggregate"` |
| NAME_EDIT_MAX_WIDTH | `360` |

### `class CreateTaskPage(QWidget)`

创建任务页：选 PDF + 任务名称 + 看/编流程 → 交给列表页建任务。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(store, parent=None)` | — |
| `current_tab() -> str` | 当前**任务类型**的键（自测/外层判断用；方法名沿用历史的 tab 口径）。 |
| `select_tab(route: str) -> None` | 程序化切任务类型（不发 ``current_changed``，自己驱动内容区）。 |
| `open_member_preview(task_id: str)` | 开（或前置）该子任务的**非模态详情预览窗**，返回窗口对象。 |
| `default_name() -> str` | 默认任务名「任务#XXXX」（XXXX = 预测的下一个任务号）。 |
| `task_name() -> str` | 本页收集到的任务名（**可能为空**＝调用方按默认口径回落）。 |
| `set_name(name: str) -> None` | 回填任务名（快路径/测试用）。 |
| `reset() -> None` | 回到**刚打开**的样子（用户 2026-10-06：上一次创建任务信息没清理）。 |
| `set_busy(busy: bool, message: str='') -> None` | 建任务进行中：锁住输入并说明在等什么。 |

##### `open_member_preview(task_id: str)`

开（或前置）该子任务的**非模态详情预览窗**，返回窗口对象。

用户 2026-11-17：「详情按钮点击，不再跳转，而是弹窗显示任务详情信息，
这个弹窗要宽一些，直接复用任务详情页，详情弹窗不阻塞页面操作其他内容，
不会发出当当当声音」——

- **非模态**：``show()``（绝 ``exec()``），创建页照常可操作；模态窗会挡
  住父窗口，"点到被挡的地方"就是那声「当当」的来源（见 ``confirm_dialog``
  纪律）；
- **同一任务不重复开**：已经开着就前置它，而不是叠出第二个窗口；
- 关窗后自动从登记表里摘掉（窗口是 ``WA_DeleteOnClose``）。

窗口实现见 :class:`desktop.pages.taskdetail.preview.TaskPreviewDialog`
（延迟导入：详情页整包很重，创建页不需要在启动时就吃进来）。
开关规则与任务流程页共用 :class:`~desktop.components.preview_windows.PreviewWindowManager`。

##### `default_name() -> str`

默认任务名「任务#XXXX」（XXXX = 预测的下一个任务号）。

⚠️ 只是**占位提示**：真正落库时 ``TaskStore.create_task`` 会用
**实际分配到的**任务号重算（占号可能顺延，见该方法说明）。所以这
里只用于 placeholder 与提示文案。

##### `reset() -> None`

回到**刚打开**的样子（用户 2026-10-06：上一次创建任务信息没清理）。

面板那份（已选 PDF / 编辑过的流程图 / 开着的编辑器）由
:meth:`CreateTaskPanel.reset` 清；这里清本页自己的两样：

- **任务名输入框**（截图里留着的正是它）；
- ``_busy`` 与控件禁用态——上一次建任务途中点「返回」会留下永久
  灰着的控件（``set_busy(True)`` 没被复原），之后这页就半残了。

⚠️ 默认名占位文字**要重算**：刚才那次创建已经占掉一个任务号，
placeholder 还写着旧的「任务#0007」就是错的（用户会以为下一个任务叫
那个号）。

##### `set_busy(busy: bool, message: str='') -> None`

建任务进行中：锁住输入并说明在等什么。

⚠️ 指纹计算与查重确认都发生在**列表页**的链路里（`_start_import`），
所以这里只能"锁住 + 说清在等"，真正的进度条不在本页。

---

## `desktop.pages.modulehub.page`

源码：[`desktop/pages/modulehub/page.py`](../../desktop/pages/modulehub/page.py)

「独立功能」入口页（用户 2026-11-17）：左侧导航只剩这一个条目，点进来
看到的是**各个独立任务的方块入口**，点方块进入对应功能页。

为什么是这一页
--------------
此前左侧导航为每个模块各摆一个条目（图片提取 / 检测版框 / 去底色 / 拼图 /
PDF排版），导航栏被五个功能占满。用户 2026-11-17：「左侧目录菜单单任务列表
不再需要，改成一个菜单『独立功能』，页面是各个单独任务的入口，页面 UI 是
各个方块排列，每个方块都是一个单任务入口。」

结构契约：

- **清单只有一份**：本页**不维护**模块清单——壳层把
  :data:`desktop.modules.MODULES`（由 ``steps/spec.py`` 的 ``nav=True`` 派生）
  传进来，方块按传入顺序摆。加一个模块 = 加一条 spec，本页零改动。
- **只做入口不做业务**：方块只发 :attr:`module_requested`，切页/惰性构造/
  路由全在壳层（``desktop/shell.py``）——本页因此可以住在 pages 里而不破坏
  「模块页不 import pages」的边界（pages → modules 只经壳层转手的元数据，
  本文件**不 import** ``desktop.modules``）。

### 模块常量

| 名称 | 值 |
| --- | --- |
| TILE_WIDTH | `240` |
| TILE_HEIGHT | `120` |

### `class ModuleHubPage(QWidget)`

「独立功能」入口页：方块网格，每个方块 = 一个独立任务的入口。

对外壳层的契约只有一个信号：:attr:`module_requested`（模块 key）。
模块元数据由壳层注入（``modules`` 参数），本页不认得 ``MODULES`` 的来源。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(modules: Sequence['Module'], parent=None)` | — |
| `tiles() -> list['_ModuleTile']` | — |
| `tile_for(key: str) -> '_ModuleTile \| None'` | 按模块 key 取方块；没有返回 ``None``。 |

---

## `desktop.pages.taskdetail.detect`

源码：[`desktop/pages/taskdetail/detect/__init__.py`](../../desktop/pages/taskdetail/detect/__init__.py)

任务详情页的 detect 检测控制器（子包入口，只做重导出）。

框坐标持久化在任务目录的 `boxes.json`（键为页面 stem）：
- 选中图片时优先读已有结果（命中则不再检测，手动框不被自动结果覆盖）；
- 子进程检测到的框写回（origin=auto）；
- 预览区拖动线框后写回（origin=manual），全程不生成新文件。

2026-11-22 起由单文件拆成子包（原因：原文件 1417 行），对外导入路径
``desktop.pages.taskdetail.detect`` 与名字完全不变。

### `class DetectMixin(DetectBoxesMixin, DetectBoxCacheMixin, DetectStatsMixin, DetectModesMixin, DetectProcessMixin, YoloExportMixin)`

依赖宿主页面提供的属性：store/task_id、detect_viewer、log_view、
detect_process/detect_cache、current_stage()。

---

## `desktop.pages.taskdetail.detect.box_cache`

源码：[`desktop/pages/taskdetail/detect/box_cache.py`](../../desktop/pages/taskdetail/detect/box_cache.py)

检测框文件的定位与整本缓存（从原 ``detect.py`` 拆出）。

### `class DetectBoxCacheMixin(DetectHost)`

本步/消费方要读的 ``boxes`` 文件，以及逐页/整本取框缓存。

---

## `desktop.pages.taskdetail.detect.boxes`

源码：[`desktop/pages/taskdetail/detect/boxes.py`](../../desktop/pages/taskdetail/detect/boxes.py)

检测框的人工干预、落库与上屏（从原 ``detect.py`` 拆出）。

### `class DetectBoxesMixin(DetectHost)`

检测框：类型协议、槽位读写、上屏与信息条。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `box_viewer()` | — |
| `box_toast(kind: str, title: str, content: str) -> None` | — |
| `box_raw_slots(path_text: str) -> list` | — |
| `box_page_is_full(_path_text: str) -> bool` | — |
| `box_image_size(path_text: str)` | — |
| `box_commit(path_text: str, slots: list, select_box=None, side='keep') -> None` | 落库 + 重画；``side`` 按需写入/清除这页的人工左右指定。 |
| `box_page_half_candidate(path_text: str) -> bool` | 这页是否**够「半幅」**（只有一个横跨整页的框）。 |
| `box_confirm(title: str, body: str, yes_text: str, cancel_text: str) -> bool` | — |
| `box_resync_kind(index: int) -> None` | 按现值回填面板的「选中框类型」高亮（类型操作结束后必调）。 |
| `box_current_path_text() -> str` | — |

##### `box_commit(path_text: str, slots: list, select_box=None, side='keep') -> None`

落库 + 重画；``side`` 按需写入/清除这页的人工左右指定。

``side`` 语义（见 ``components.box_kinds.SIDE_KEEP``）：``"left"`` /
``"right"`` 写入、``None`` 清除、``"keep"`` 不动。

⚠️ **先写 side、再上屏**：``_store_slots`` → ``_apply_boxes`` 会读这一页
的指定值来决定标签/面板高亮（``box_kinds``）。反过来（先上屏后写）第一次
点击上屏用的还是**旧 side**，界面看着没切换，必须再点一次才生效——用户
2026-10-17 报的「第一下只是把按钮点亮、等一小会点第二下才切」就是这个。

##### `box_page_half_candidate(path_text: str) -> bool`

这页是否**够「半幅」**（只有一个横跨整页的框）。

判据本体在 ``utils.book_layout.is_single_wide_half``；这里只取数。
⚠️ 页级判据（用户 2026-10-23，任务 0004）：不要求整本书是单栏书。

##### `box_resync_kind(index: int) -> None`

按现值回填面板的「选中框类型」高亮（类型操作结束后必调）。

⚠️ 分段控件在按下那一刻就把滑块移到了被点的段，而有些点击本来就不会
改数据（普通半幅页点另一侧、整幅声明被取消）——不回填就会停在"看起来
切了、其实没切"的位置（用户 2026-10-17 报「切换有问题」）。

---

## `desktop.pages.taskdetail.detect.cache`

源码：[`desktop/pages/taskdetail/detect/cache.py`](../../desktop/pages/taskdetail/detect/cache.py)

``detect_cache`` 的带版本号容器（从原 ``detect.py`` 拆出）。

### `class VersionedBoxCache(dict)`

``detect_cache`` 的带版本号版：任何写入都自增 ``version``。

给"整书判据"（单栏书结论 / 逐页检测框）做缓存失效用——那些判据要遍历
全部页并读 ``boxes.json``，不能每次重算。用户在第二步改框会写这份缓存
⇒ 版本号自增 ⇒ 判据缓存失效，不会拿旧框去命名产物。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(*args, **kwargs) -> None` | — |
| `clear() -> None` | — |

---

## `desktop.pages.taskdetail.detect.modes`

源码：[`desktop/pages/taskdetail/detect/modes.py`](../../desktop/pages/taskdetail/detect/modes.py)

识别方式（自动 / 人工标注）与「沿用上一页标注」（从原 ``detect.py`` 拆出）。

### `class DetectModesMixin(DetectHost)`

面板参数读取、识别方式切换落盘、上一页框的沿用。

---

## `desktop.pages.taskdetail.detect.process`

源码：[`desktop/pages/taskdetail/detect/process.py`](../../desktop/pages/taskdetail/detect/process.py)

单页检测子进程与输出解析（从原 ``detect.py`` 拆出）。

### `class DetectProcessMixin(DetectHost)`

手动触发单页检测、进程生命周期与 JSON Lines 输出解析。

---

## `desktop.pages.taskdetail.detect.stats`

源码：[`desktop/pages/taskdetail/detect/stats.py`](../../desktop/pages/taskdetail/detect/stats.py)

第二步的检测结果统计与全书形态结论（从原 ``detect.py`` 拆出）。

### `class DetectStatsMixin(DetectHost)`

按页形态分类计数，并把全书结论同步给预览控件。

---

## `desktop.pages.taskdetail.detect.yolo`

源码：[`desktop/pages/taskdetail/detect/yolo.py`](../../desktop/pages/taskdetail/detect/yolo.py)

「导出YOLO标注」的卡片显隐与后台导出（从原 ``detect.py`` 拆出）。

### `class YoloExportMixin(DetectHost)`

导出卡片显隐、导出请求与后台 job 的完成播报。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `export_yolo_labels() -> None` | 导出 YOLO 数据集切片：先弹窗，确认后在后台线程复制图片 + 写标签。 |

##### `export_yolo_labels() -> None`

导出 YOLO 数据集切片：先弹窗，确认后在后台线程复制图片 + 写标签。

导出的页面清单就是第二步左栏那份（``_manifest_paths``，只含还存在的
文件）；**没有框的页也照导**（图片 + 空标签 = 负样本，用户 2026-10-16）。
弹窗的两个默认值都取**本任务上次记住的那一份**（名称 + 导出目录，存在
任务目录的 ``ui.json`` 里，见 ``store.ui_state``）——用户 2026-10-16：
「导出目录，和前缀都要保存下来，跟任务绑定」。

**没记过时**：导出目录默认文档目录（``YoloExportPanel`` 自己兜底）、
名称默认任务号（``_yolo_dataset_name``）。

---

## `desktop.pages.taskdetail.flow_mixin`

源码：[`desktop/pages/taskdetail/flow_mixin.py`](../../desktop/pages/taskdetail/flow_mixin.py)

任务详情页的 BPM 流程入口（查看 / 编辑本任务流程）。

对应 ``docs/tasks/bpm.md``：

> 按照 bpmn 节点渲染节点……**同时可以修改 bpmn 节点**

## 数据流（2026-10-05 第二轮：bpmn 文件成为真源）

::

    tasks/<任务号>/flow.bpmn  ──读──>  FlowDiagram  ──渲染──>  弹窗
              ▲                             │
              └──────── 保存（原子写）───────┘

页面渲染的是**文件本身**（节点类型 + 坐标 + 折点都来自文件），所以用
bpmn.io 画的图进页面长得一样。

## 为什么是 Mixin

页头那个「查看/编辑流程」按钮的行为只跟"BPM 流程"有关（读 ``flow.bpmn``、
落盘、提示重进），跟页面其他职责（预览、打印、执行）都无关。单独一个 Mixin
保持 :class:`TaskDetailPage` 不再胖，也让这段逻辑能单独被自测实例化验证。

## ⚠️ 改完流程为什么不自动重建页面

⚠️ **这段取舍只针对"详情页内直接改流程"这条老路径**（``_open_flow_panel``/
``_apply_flow_diagram``，弹窗版，2026-10-06 起已不是主流入口）。

页面此刻**可能正跑着某一阶段**（进度条在动、worker 在跑），直接重建会把运行
态撕碎（进度乱跳、按钮状态错乱）。所以这条老路径只**落盘 + 提示**。

⚠️ **主流路径（详情页页头 → 流程编辑二级页 → 保存）不受这条限制**：
那条链路是**整页切换**，用户本来就站在流程页上，回详情页是一次
``open_detail`` → ``set_task`` 全量重载，**步骤条当场按新图重排**，不必
"重新进入任务"（用户 2026-10-06 报障"编辑后顶部流程图没立即更新"）。
真遇到"步骤在跑导致重载被拒"时，壳层会切回详情页**并说明**，
不再静默把人留在流程页上。

### `class FlowMixin`

详情页的流程查看/编辑入口。

---

## `desktop.pages.taskdetail.history`

源码：[`desktop/pages/taskdetail/history.py`](../../desktop/pages/taskdetail/history.py)

任务详情页的历史执行配置控制器：回填最近参数、历史下拉框。

### `class HistoryMixin`

依赖宿主页面提供的属性：store/task_id、control_stack、step_bar、
history_combo、_toast()。

---

## `desktop.pages.taskdetail.imposition.detail`

源码：[`desktop/pages/taskdetail/imposition/detail.py`](../../desktop/pages/taskdetail/imposition/detail.py)

拼版共享基元的**拼版详情**分片：视图灌装、进详情、切任务复位。

### `class DetailMixin(ImpositionBaseHost)`

拼版视图刷新、详情切换与任务切换复位。

---

## `desktop.pages.taskdetail.imposition.document`

源码：[`desktop/pages/taskdetail/imposition/document.py`](../../desktop/pages/taskdetail/imposition/document.py)

拼版共享基元的**文档读写**分片：拼版文档、作用域与成品目录。

### `class DocumentMixin(ImpositionBaseHost)`

拼版文档读写、节点作用域、成品输出目录与启用开关落盘。

---

## `desktop.pages.taskdetail.imposition.mixin`

源码：[`desktop/pages/taskdetail/imposition/mixin.py`](../../desktop/pages/taskdetail/imposition/mixin.py)

拼版共享基元与 Mixin 装配。

### `class ImpositionBaseMixin(NodeVisibilityMixin, DocumentMixin, SourcesMixin, DetailMixin, PrintSourceMixin)`

拼版共享基元：节点可见性、文档读写、取图切换、详情进出。

依赖宿主页面提供：store/task_id、control_stack、step_bar、
_select_stage()、_set_stage_status()、_toast()、log_view。

### `class ImpositionMixin(ImpositionPagesMixin, ImpositionLayoutMixin, ImpositionBaseMixin)`

「图片拼版」节点控制器 = 模块一（页管理） + 模块二（版面/合成） + 基元。

方法查找顺序：模块一 → 模块二 → 共享基元；三个文件互不 import，
只经 ``self`` 在组合后的宿主页面上协作。

---

## `desktop.pages.taskdetail.imposition.node_visibility`

源码：[`desktop/pages/taskdetail/imposition/node_visibility.py`](../../desktop/pages/taskdetail/imposition/node_visibility.py)

拼版共享基元的**节点可见性**分片：节点是否在流程里、三态同步到流程条。

### `class NodeVisibilityMixin(ImpositionBaseHost)`

节点可见性、启用开关判据与步骤条三态同步。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `imposition_effective() -> bool` | 拼版这一步**当前能不能真跑**（节点在流程里 + 用户勾了）。 |

##### `imposition_effective() -> bool`

拼版这一步**当前能不能真跑**（节点在流程里 + 用户勾了）。

与 :meth:`imposition_active`（"用户意图：勾没勾"）**刻意分开**：
勾了但流程图里没这一步，**不会**真跑。取图来源认这个，步骤条
"生效态"也认这个。

---

## `desktop.pages.taskdetail.imposition.print_source`

源码：[`desktop/pages/taskdetail/imposition/print_source.py`](../../desktop/pages/taskdetail/imposition/print_source.py)

拼版共享基元的**第四步取图来源刷新**分片。

### `class PrintSourceMixin(ImpositionBaseHost)`

第四步取图目录的内容标记与待打印列表刷新。

---

## `desktop.pages.taskdetail.imposition.sources`

源码：[`desktop/pages/taskdetail/imposition/sources.py`](../../desktop/pages/taskdetail/imposition/sources.py)

拼版共享基元的**源图与生效**分片：候选源图、产物角色、第四步取图来源。

### `class SourcesMixin(ImpositionBaseHost)`

拼版源图清单、产物角色映射、生效判据与第四步取图目录。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `imposition_source_files() -> list[Path]` | 可挑选的源图：**拼版这一步的 pages 端口**指向的目录。 |
| `imposition_role_map() -> dict[str, str]` | ``{产物 label: role}``（来自上游检测节点的提交计划，拼版配对用）。 |
| `imposition_active() -> bool` | 拼版**是否已启用**（用户勾了「在流程中启用图片拼版」就是启用）。 |
| `imposition_has_pages() -> bool` | 拼版文档里**至少有一页**版面（能不能真的合成出图）。 |
| `print_source_dir() -> Path` | 第四步的取图目录：拼版生效 → stages/imposition，否则 stages/rembg。 |

##### `imposition_source_files() -> list[Path]`

可挑选的源图：**拼版这一步的 pages 端口**指向的目录。

⚠️ 此前这里写死 ``store.rembg_output_dir()``（＝``stages/rembg``）——
那是**问输入却写成写死**：自定义流程把连线改了（或者压根没有去底色
那一格）时，它会去读一个永远不会被产出的目录，于是「＋选择拼版」弹
"没有可拼版的图片，请先提交本次任务"——而那一步压根不在流程里。
现在与 :meth:`print_source_dir` 同构，走 ``store.stage_input``。

⚠️ ``imposition_active`` 必须传 **True**（不是 ``imposition_effective()``）：
这里问的是"**如果**拼版要跑，它的输入来自谁"，与开关无关。开关没勾时
状态机把 ``imposition`` 剔出 active 集合，节点粒度的回溯连起点都不认
（``_node_producers`` 直接返回空），于是退回静态声明 ``rembg``——那是
默认流程里拼版的**下游**。用户 2026-11-03 自定义流程实测：选图弹窗的
候选跟着开关变（勾了是上一步、没勾是下一步去底色结果）。

##### `imposition_role_map() -> dict[str, str]`

``{产物 label: role}``（来自上游检测节点的提交计划，拼版配对用）。

读不到（旧任务没有计划 / 没有检测节点）就返回空字典——调用方据此保持
纯文件名行为，不会因为缺计划把整幅图错配对。

⚠️ 返回值**额外带同一页的文件名别名**（见
:func:`desktop.services.imposition.expand_role_aliases`）：计划按产物
label 记身份，而下游文件名可能跨版本不一致（计划无后缀、旧产物还带
``-l``/``-r``，或反之）——不补别名就查不到角色，只能回落成整幅、两张
拆开（任务 0004）。

##### `imposition_active() -> bool`

拼版**是否已启用**（用户勾了「在流程中启用图片拼版」就是启用）。

⚠️ **只看勾没勾，不看有没有拼版页**（用户 2026-10-03 口径："如果启用了
拼版，则最后一步生成 pdf 的数据来源就是拼版"）。早先这里额外要求
"至少有一页"，于是勾了开关却还没拼页时——取图仍走去底色、流程条仍是
灰虚线 + 绕行线，用户看到的就是"启用了却不生效"。「有没有拼版页」是
另一件事（能不能真出东西），走 :meth:`imposition_has_pages`。

⚠️ 这是**流程级**的判据（决定第四步取图来源），开关只有一份、存在主节点
那份 ``drafts/imposition.json`` 里（见 :meth:`_imposition_flag_scope`）。
⚠️ **流程条上每个拼版节点的"已选择/绿勾"不看它**（2026-10-18）：那一格
表达"这一步处理到哪了"，判据是该节点自己有没有拼版页
（见 :meth:`_sync_imposition_nodes`）。

##### `imposition_has_pages() -> bool`

拼版文档里**至少有一页**版面（能不能真的合成出图）。

与 :meth:`imposition_active` 分开：启用是**用户意图**（决定取图来源），
有页是**当前进度**（决定要不要提示"还没拼版，PDF排版没有输入"）。

##### `print_source_dir() -> Path`

第四步的取图目录：拼版生效 → stages/imposition，否则 stages/rembg。

⚠️ 走的是 :mod:`desktop.steps.ports` 的**条件连线**（"print 的 pages
端口由谁供给"），不是在这里 if/else 挑目录——BPM 换上游时只改连线表，
这一行不用动。

---

## `desktop.pages.taskdetail.imposition_layout.compose`

源码：[`desktop/pages/taskdetail/imposition_layout/compose.py`](../../desktop/pages/taskdetail/imposition_layout/compose.py)

模块二「拼版操作」的**后台合成**分片：防抖排期、增量合成、签名记录。

### `class ComposeMixin(ImpositionLayoutHost)`

拼版成品合成：防抖排期、单飞/补轮、增量签名与打印源通知。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `cancel_imposition_compose() -> None` | 终止正在进行的后台拼版合成（右栏进度条右侧的图标按钮）。 |

##### `cancel_imposition_compose() -> None`

终止正在进行的后台拼版合成（右栏进度条右侧的图标按钮）。

子进程模式（默认）：kill 合成服务——已写出的页是**原子落盘**、签名也
逐页记下了，下次只补剩下没合成的页；进程内线程模式（自测）：置取消
标记 → ``worker.cancel()``，当前页做完就停。两种模式收尾统一走
``_on_imposition_composed``：那边看到取消标记就不再自动补轮。

---

## `desktop.pages.taskdetail.imposition_layout.constants`

源码：[`desktop/pages/taskdetail/imposition_layout/constants.py`](../../desktop/pages/taskdetail/imposition_layout/constants.py)

拼版版面控制器的常量（防抖窗口 / 让路阈值 / 签名侧车后缀）。

从 ``imposition_layout.py`` 按职责拆出：常量集中在这里，其余子模块只读不写。

### 模块常量

| 名称 | 值 |
| --- | --- |
| COMPOSED_SIGS_SUFFIX | `".composed.json"` |
| COMPOSE_DEBOUNCE_MS | `150` |
| EDIT_COMMIT_DEBOUNCE_MS | `250` |
| THUMB_REFRESH_DEBOUNCE_MS | `2000` |
| PRINT_WAIT_POLL_MS | `100` |
| PRINT_WAIT_TIMEOUT_MS | `120000` |
| COMPOSE_YIELD_TO_THUMBS_MS | `250` |
| COMPOSE_YIELD_MAX_MS | `20000` |
| COMPOSE_YIELD_MIN_PAGES | `3` |

---

## `desktop.pages.taskdetail.imposition_layout.layout_ops`

源码：[`desktop/pages/taskdetail/imposition_layout/layout_ops.py`](../../desktop/pages/taskdetail/imposition_layout/layout_ops.py)

模块二「拼版操作」的**版面操作**分片：旋转、复位、删除选中图片。

### `class LayoutOpsMixin(ImpositionLayoutHost)`

画布版面操作：整体/单图旋转、复位本页版面、删除选中图片。

---

## `desktop.pages.taskdetail.imposition_layout.mixin`

源码：[`desktop/pages/taskdetail/imposition_layout/mixin.py`](../../desktop/pages/taskdetail/imposition_layout/mixin.py)

拼版版面控制器（模块二）的 Mixin 装配。

### `class ImpositionLayoutMixin(LayoutOpsMixin, PreviewMixin, PersistMixin, ComposeMixin)`

拼版版面操作（模块二）：旋转/复位、版面落盘、防抖后台合成。

---

## `desktop.pages.taskdetail.imposition_layout.persist`

源码：[`desktop/pages/taskdetail/imposition_layout/persist.py`](../../desktop/pages/taskdetail/imposition_layout/persist.py)

模块二「拼版操作」的**版面落盘与状态行**分片。

### `class PersistMixin(ImpositionLayoutHost)`

版面改动落盘（拖动/缩放/旋转）与状态行刷新。

---

## `desktop.pages.taskdetail.imposition_layout.preview`

源码：[`desktop/pages/taskdetail/imposition_layout/preview.py`](../../desktop/pages/taskdetail/imposition_layout/preview.py)

模块二「拼版操作」的**预览与编辑**分片：整页预览、定位、右键编辑回写。

### `class PreviewMixin(ImpositionLayoutHost)`

画布双击预览、右键「预览/编辑图片」与编辑回写的生效链。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `close_imposition_zoom_popup() -> None` | 关掉拼版预览弹窗（内容失效时调：切任务等）。 |

---

## `desktop.pages.taskdetail.imposition_pages.mixin`

源码：[`desktop/pages/taskdetail/imposition_pages/mixin.py`](../../desktop/pages/taskdetail/imposition_pages/mixin.py)

拼版页管理控制器（模块一）的 Mixin 装配。

### `class ImpositionPagesMixin(PagesStateMixin, PickerMixin, PageOpsMixin, ThumbnailsMixin)`

拼版页管理（模块一）：启用开关、加页、删页、清空。

---

## `desktop.pages.taskdetail.imposition_pages.page_ops`

源码：[`desktop/pages/taskdetail/imposition_pages/page_ops.py`](../../desktop/pages/taskdetail/imposition_pages/page_ops.py)

模块一「选择拼版」的**页序/删页**分片：切页、批量删除、排序、插入、释放、清空。

### `class PageOpsMixin(ImpositionPagesHost)`

切页、页序调整、删页/释放与清空。

---

## `desktop.pages.taskdetail.imposition_pages.picker`

源码：[`desktop/pages/taskdetail/imposition_pages/picker.py`](../../desktop/pages/taskdetail/imposition_pages/picker.py)

模块一「选择拼版」的**弹窗选图**分片：候选池、上传解析、加页/新增图片。

### `class PickerMixin(ImpositionPagesHost)`

「选择拼版 / 新增图片」弹窗：候选图、上传复制与成页。

---

## `desktop.pages.taskdetail.imposition_pages.state`

源码：[`desktop/pages/taskdetail/imposition_pages/state.py`](../../desktop/pages/taskdetail/imposition_pages/state.py)

模块一「选择拼版」的**启用状态**分片：读写开关与勾选回调。

### `class PagesStateMixin(ImpositionPagesHost)`

拼版启用开关：读盘、落盘与勾选回调。

---

## `desktop.pages.taskdetail.imposition_pages.thumbnails`

源码：[`desktop/pages/taskdetail/imposition_pages/thumbnails.py`](../../desktop/pages/taskdetail/imposition_pages/thumbnails.py)

模块一「选择拼版」的**左列缩略图**分片：可视窗口、实体管理者与刷新。

### `class ThumbnailsMixin(ImpositionPagesHost)`

左列页面缩略图的可见窗口、实体管理者与重生成。

---

## `desktop.pages.taskdetail.manifest.aggregate`

源码：[`desktop/pages/taskdetail/manifest/aggregate.py`](../../desktop/pages/taskdetail/manifest/aggregate.py)

聚合任务的成员产物汇集与定期刷新。

### `class ManifestAggregateMixin`

聚合任务输入汇集（只搬产出，拼版例外）。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `refresh_aggregate_inputs() -> None` | 页头按钮：**重新汇集**成员产物（成员后来重跑过某一步时用）。 |
| `restart_aggregate_ingest(task_id: str) -> bool` | **已经确认过**要重取数时直接开工（不弹确认框，返回是否真起了）。 |

##### `refresh_aggregate_inputs() -> None`

页头按钮：**重新汇集**成员产物（成员后来重跑过某一步时用）。

聚合任务的输入与产出是"创建那一刻"的**快照**（按成员顺序复制，见
:mod:`desktop.services.aggregate_ingest`）。成员重跑之后这份快照就
过期了，而聚合任务的成员/顺序是创建时定的——没有这个入口，用户只能
删掉聚合任务重选一遍成员。

⚠️ 会**覆盖**聚合任务现有的输入/产出（只动 ``NNN_`` 前缀的文件与
起点那条合成记录），所以先弹确认框；确认后整套搬运在后台跑。

##### `restart_aggregate_ingest(task_id: str) -> bool`

**已经确认过**要重取数时直接开工（不弹确认框，返回是否真起了）。

供流程页"改了起始节点"用（用户 2026-11-18）：起点一变，旧起点汇集的
输入与处理结果就作废了，必须立刻按新起点重取一遍——否则详情页那一步
永远没有数据，用户还得自己去点页头那颗 ⟳。

⚠️ 不做确认：调用方（``TaskFlowPage._on_done``）已经弹过"历史数据
作废"的确认框，这里再问一次就是重复打扰。

---

## `desktop.pages.taskdetail.manifest.pages`

源码：[`desktop/pages/taskdetail/manifest/pages.py`](../../desktop/pages/taskdetail/manifest/pages.py)

页面清单的增删与插入（插入/上传的落点由 services 决定）。

### `class ManifestPagesMixin`

页面增删、插入图片/文件夹、打开任务目录。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `delete_selected_page() -> None` | 删除当前选中的页面：按路径反查 manifest 下标后落盘。 |
| `insert_pages_from_folder() -> None` | 「选文件夹」按钮：把**一个目录**里的图片批量插进来（用户 2026-10-06）。 |
| `insert_pages() -> None` | 「＋」按钮：插入**图片**（可多选），复制到当前这一步的输入目录。 |

##### `delete_selected_page() -> None`

删除当前选中的页面：按路径反查 manifest 下标后落盘。

预览行号不能直接用于删除——文件缺失会导致查看器行号与清单下标错位；
故先经 _viewer_index_to_manifest_index 按路径反查真实下标再 pop，
删除后刷新预览并同步 detect/extract 两侧。

##### `insert_pages_from_folder() -> None`

「选文件夹」按钮：把**一个目录**里的图片批量插进来（用户 2026-10-06）。

为什么要单独一条：``QFileDialog.getOpenFileNames``（原
:meth:`insert_pages` 用的）**选不了目录**——原生 Windows 对话框只接受
文件。而"把整本扫描结果的文件夹丢进来"恰恰是最自然的批量用法，所以
必须有一个**目录**选择框。

展开规则复用 :meth:`StepSpec.collect_files`：先看顶层，顶层空而只有
一个子目录装着图就下钻那一层；**多个子目录各装图时不猜**（返回空并
提示），因为把不同书的页混在一起要到看结果时才发现错了。

##### `insert_pages() -> None`

「＋」按钮：插入**图片**（可多选），复制到当前这一步的输入目录。

弹框选图后用当前选中行经路径反查得到 manifest 插入锚点；文件缺失时
查看器行号与清单下标会错位，必须用路径。

⚠️ **想整目录导入走「📁 选文件夹」按钮**（:meth:`insert_pages_from_folder`）
——``getOpenFileNames`` 选不了目录，别指望在这里选中文件夹。

⚠️ **复制目标必须问"这一步的输入在哪"，不能写死 extract 目录**
（用户 2026-10-06）。自定义流程里第一个节点可能是「检测版框」，
它的 ``pages`` 输入既不是 extract 目录、也还没有任何上游产物——
写死 extract 目录的后果是"图插进去了，这一步却还是读不到"
（界面表现为插完左侧列表空着）。这里走
``store.stage_input``，它在无上游时回落到 ``stages/input/``，
与执行时读的是**同一个目录**。

---

## `desktop.pages.taskdetail.manifest.reconcile`

源码：[`desktop/pages/taskdetail/manifest/reconcile.py`](../../desktop/pages/taskdetail/manifest/reconcile.py)

页面清单按 stem 对齐到目录里的实际文件（独立任务页复用）。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `reconcile_page_files(pages: list[dict], directory: Path) -> tuple[list[dict], int]` | 把页面清单按 **stem** 对齐到目录里的实际文件（jpg/png 等格式都支持）。 |

#### `reconcile_page_files(pages: list[dict], directory: Path) -> tuple[list[dict], int]`

把页面清单按 **stem** 对齐到目录里的实际文件（jpg/png 等格式都支持）。

- 清单里的路径还在 → 原样保留；
- 路径不在、但有同 stem 的其它格式（png ↔ jpg）→ 换成实际存在的那个；
- 同 stem 同时有多个格式 → 优先保留原后缀，否则取目录里排序后的第一个；
- 完全找不到同 stem → 原样保留（由 ``_manifest_paths`` 过滤），不清空清单。

返回 ``(新清单, 对上的页数)``。对上的页数为 0 表示上游整批换了产物，
调用方应整表重建；目录读不了时返回 ``-1``，调用方保持原样（不误清空）。

---

## `desktop.pages.taskdetail.manifest.source_pick`

源码：[`desktop/pages/taskdetail/manifest/source_pick.py`](../../desktop/pages/taskdetail/manifest/source_pick.py)

选择/替换源文件：后台算指纹、查重确认、换源后复位产物。

### `class ManifestSourcePickMixin`

选择与替换源文件（指纹 / 查重 / 产物复位）。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `resizeEvent(event) -> None` | 窗口尺寸变了：让「缺源 PDF」提示层**跟着重铺**。 |
| `showEvent(event) -> None` | 页面真正显示出来：把「缺源 PDF」提示层铺到**最终**尺寸上。 |

##### `resizeEvent(event) -> None`

窗口尺寸变了：让「缺源 PDF」提示层**跟着重铺**。

⚠️ 这正是 qfluentwidgets ``MaskDialogBase`` 踩的坑（用户2026-10-06
截图：遮罩只盖住页面左上角一小块）：它只在**构造那一刻**读一次
``parent.width()``，之后不跟随。我们的提示层每次显示都重铺，但**显示
期间**窗口还会变（用户拖窗口、最大化），所以这里再补一次。

⚠️⚠️ **别用 ``prompt.isVisible()`` 当条件**（用户 2026-10-06 报"第一次
进入没有弹窗、第二次才有"）：``set_task`` 是**先于**
``setCurrentWidget`` 跑的（见 :meth:`ModuleShell.open_detail`），那一刻
页面还没被显示，``show()`` 过的子控件 ``isVisible()`` 仍为 **False**
（Qt 的 isVisible 看整条祖先链）。于是"首次进入"这一路恰好被这个条件
拦掉，留在 ``640x480`` 时代算出的**零高度**遮罩上（实测
``mask=(0, 491, 640, 0)``）——用户看到的就是"压根没弹"。
重铺一个隐藏的层是无害的，所以这里只判"有没有建过"。

##### `showEvent(event) -> None`

页面真正显示出来：把「缺源 PDF」提示层铺到**最终**尺寸上。

⚠️⚠️ 这是"第一次进入不弹"的**正主修复**（用户 2026-10-06报障）。
第一次进入时序是 ``set_task`` → ``setCurrentWidget``，而 ``set_task``
里就调了 ``show_prompt()``：那一刻详情页刚被 ``addWidget`` 进栈、**还没
布局**，尺寸是 QWidget 默认的 ``640x480``、``_content_top()`` 返回布局
未跑时的垃圾值（实测 491）。遮罩于是是 ``(0, 491, 640, 0)``——**高度
0**，看上去就是"没弹"。

``showEvent`` 是布局与尺寸都已就绪的第一个时刻（QStackedWidget 切页会先
resize 子控件再 show），在这里重铺一次就对了。⚠️ 别改成"在
``set_current`` 里同步重铺"：那时候尺寸同样还是旧的。

这里也**顺带兜住"每次进入都弹"**：用户答过「稍后再说」再切回来时，
``set_task`` 跑在页面还看不见的时候，``show_prompt()`` 铺的是旧几何；
真正显示出来时这一句会重新 ``show_prompt()``（内部先重铺再 show），
用户看到的才是铺好的那一版。

---

## `desktop.pages.taskdetail.manifest.source_prompt`

源码：[`desktop/pages/taskdetail/manifest/source_prompt.py`](../../desktop/pages/taskdetail/manifest/source_prompt.py)

缺源提示：入口输入类型判定、页内提示层、页头按钮红框高亮。

### `class ManifestSourcePromptMixin`

缺源提示层与入口工具按钮高亮。

---

## `desktop.pages.taskdetail.manifest.sync`

源码：[`desktop/pages/taskdetail/manifest/sync.py`](../../desktop/pages/taskdetail/manifest/sync.py)

页面清单与当前步骤输入目录的对齐（含聚合任务起点判定）。

### `class ManifestSyncMixin`

清单同步：把页面清单对齐到当前步骤的输入目录。

---

## `desktop.pages.taskdetail.manifest.thumbs`

源码：[`desktop/pages/taskdetail/manifest/thumbs.py`](../../desktop/pages/taskdetail/manifest/thumbs.py)

页面清单的缩略图与尺寸：图头尺寸缓存、编辑回写后的刷新、入口预热。

### 模块常量

| 名称 | 值 |
| --- | --- |
| _ENTRY_THUMB_WARM_LIMIT | `60` |

### `class ManifestThumbsMixin`

缩略图/尺寸提供与编辑回写后的刷新。

---

## `desktop.pages.taskdetail.manifest.widget`

源码：[`desktop/pages/taskdetail/manifest/widget.py`](../../desktop/pages/taskdetail/manifest/widget.py)

任务详情页页面清单控制器的装配点（由 ``manifest.py`` 拆出，只搬不改）。

- sync：清单与输入目录对齐、聚合起点判定
- thumbs：页缩略图、尺寸、编辑回写后的刷新
- pages：页面增删 / 插入 / 打开目录
- aggregate：聚合任务输入汇集与刷新
- source_prompt：缺源提示层、入口动作高亮
- source_pick：选择/替换源文件、查重与产物复位
- reconcile：清单按 stem 对齐到目录实际文件
- thumbs 里定义 ``_ENTRY_THUMB_WARM_LIMIT``，``source_prompt`` 里定义
  ``_set_tool_highlight``。

### `class PageListMixin(ManifestSyncMixin, ManifestThumbsMixin, ManifestPagesMixin, ManifestAggregateMixin, ManifestSourcePromptMixin, ManifestSourcePickMixin)`

页面清单控制器：清单维护、缩略图/尺寸提供、页面增删。

---

## `desktop.pages.taskdetail.page.constants`

源码：[`desktop/pages/taskdetail/page/constants.py`](../../desktop/pages/taskdetail/page/constants.py)

任务详情页模块级常量。

### 模块常量

| 名称 | 值 |
| --- | --- |
| INPUT_NODE_POLL_MS | `1200` |

---

## `desktop.pages.taskdetail.page.edit_menu`

源码：[`desktop/pages/taskdetail/page/edit_menu.py`](../../desktop/pages/taskdetail/page/edit_menu.py)

任务详情页「编辑」菜单按当前阶段分派（删除/插入/下载/打印）。

### `class EditMenuMixin`

「编辑」菜单：按当前阶段分派 can_edit_* / edit_* 四对方法。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `can_edit_delete_selected() -> bool` | — |
| `edit_delete_selected() -> None` | — |
| `can_edit_insert_images() -> bool` | — |
| `edit_insert_images() -> None` | — |

---

## `desktop.pages.taskdetail.page.lifecycle`

源码：[`desktop/pages/taskdetail/page/lifecycle.py`](../../desktop/pages/taskdetail/page/lifecycle.py)

任务详情页的收尾：toast、关窗口、关前补发、停全部 worker。

### `class PageLifecycleMixin`

页面收尾与关窗前补发。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `closeEvent(event) -> None` | 关闭页面时杀掉并等待 worker/detect 子进程，并关停所有后台线程。 |
| `flush_layout_pending() -> None` | 把各处"未提交的界面改动"补发/落盘（关窗口、切步骤、切页前都要调）。 |
| `shutdown_all_workers() -> None` | 连同各预览控件自己的缩略图线程一起收尾。 |

##### `closeEvent(event) -> None`

关闭页面时杀掉并等待 worker/detect 子进程，并关停所有后台线程。

详情页持有 QProcess 与多个 WorkerHost 线程；先 kill 正在跑的执行/
检测子进程并等待（最多 1.5s），再 shutdown_all_workers 收尾其余线程，
最后接受关闭事件，避免解释器退出时被强杀崩溃。

##### `flush_layout_pending() -> None`

把各处"未提交的界面改动"补发/落盘（关窗口、切步骤、切页前都要调）。

目前是第四步的版面画布与拼版画布：拖动中不落盘，只在松手/补发时提交。

⚠️ **只按具体的类 `findChildren`，绝不用 `getattr(widget, ...)` 探测能力**：
四个阶段面板是 `LazyPanelHost`，属性转发（`__getattr__`）会**立刻把面板
构造出来**——那就把用户要求的「不进去就不建」破坏掉了。（2026-09-26 自己
踩到：写成 `getattr(w, "flush_pending", None)` 之后，`detail_prewarm`
护栏直接红成"四个面板全建"。）
⚠️ 拼版画布是**直接构造**的（不在 LazyPanelHost 里），按类查安全。

##### `shutdown_all_workers() -> None`

连同各预览控件自己的缩略图线程一起收尾。

页面自身、PDF 预览、打印预览、缩略图条分别持有 WorkerHost 的线程，
只停页面的会让其余线程在解释器退出时被强杀（偶发崩溃/卡顿）。

---

## `desktop.pages.taskdetail.page.nodes`

源码：[`desktop/pages/taskdetail/page/nodes.py`](../../desktop/pages/taskdetail/page/nodes.py)

任务详情页的节点索引：流程槽位、节点寻址、当前阶段。

### `class NodeIndexMixin`

节点索引与槽位查询（B 方案：同一步骤可有多个节点实例）。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `flow_slots() -> tuple` | 本任务流程投影出的**界面槽位**（BPM 驱动界面的唯一入口）。 |
| `step_at_index(index: int) -> str \| None` | 步骤条格序 → **界面步骤 key**；这一格不在本流程里返回 ``None``。 |
| `stage_at_index(index: int) -> str \| None` | 步骤条格序 → **运行阶段**（``control_stack`` 页号语义那一层）。 |
| `stack_index_of(index: int) -> int` | 步骤条格序 → ``control_stack`` / ``preview_stack`` 的页号。 |
| `bar_index_of_step(step: str) -> int \| None` | 界面步骤 key → 步骤条格序；这一步不在本流程里返回 ``None``。 |
| `flow_entry_step() -> str \| None` | 本流程**第一个真实步骤**的 step key（跳过可选节点）。 |
| `stage_at_stack_index(page: int) -> str \| None` | ``control_stack`` / ``preview_stack`` **页号** → 运行阶段。 |
| `bar_index_of_node(node_id: str \| None) -> int \| None` | **节点实例 id** → 它在步骤条上占的那一格（``None`` = 本流程里没有它）。 |
| `node_at_index(index: int) -> str \| None` | 步骤条**格序** → 该格对应的**节点实例 id**（没有节点返回 ``None``）。 |
| `current_node() -> str \| None` | 当前格对应的**节点实例 id**（没有则为 ``None``）。 |
| `node_of_stage(stage: str) -> str \| None` | 该运行阶段在**当前上下文**对应的**节点 id**。 |
| `node_display_suffix(node_id: str \| None) -> str` | 节点在界面上的**区分后缀**：同一步骤有多个节点时给「（2）」，否则空串。 |
| `panel_host_of_step(step: str) -> Any` | 界面步骤 key → ``control_stack`` 里那一页的宿主控件。 |
| `stack_index_of_step(step: str) -> int \| None` | 界面步骤 key → 两个栈的页号；这一步不在本流程里返回 ``None``。 |
| `current_stage() -> str` | 返回当前所处阶段的key（extract/detect/rembg/print/imposition）。 |

##### `flow_slots() -> tuple`

本任务流程投影出的**界面槽位**（BPM 驱动界面的唯一入口）。

没有任务（构造期/已离开）时给**默认流程**的槽位表，让步骤条在
还没有任务时也能正常建出来——它此时只是个静态展示。

⚠️ 步骤条上那一格的 ``bar_index`` 就是 :attr:`StepBar._current` 的
语义；``stack_index`` 才是 ``control_stack`` / ``preview_stack`` 的页号。
两者在默认流程下与旧的 ``STAGES[index]`` 逐值相等（自测 ``detail_structure``
钉死），所以换流程不用改栈的建页。

##### `step_at_index(index: int) -> str | None`

步骤条格序 → **界面步骤 key**；这一格不在本流程里返回 ``None``。

取代旧代码里的 ``STAGES[index]``（自定义流程下那个下标可能根本不存在）。

##### `stage_at_index(index: int) -> str | None`

步骤条格序 → **运行阶段**（``control_stack`` 页号语义那一层）。

取代 ``ports.spec_for_stage(STAGES[index])`` 里的 ``STAGES[index]``。

##### `stack_index_of(index: int) -> int`

步骤条格序 → ``control_stack`` / ``preview_stack`` 的页号。

这一格不在本流程里时**兜回 0**（回第一步）并由调用方按"没找到"
处理——绝不能拿一个越界页号去 ``setCurrentIndex``。

##### `flow_entry_step() -> str | None`

本流程**第一个真实步骤**的 step key（跳过可选节点）。

⚠️ "第一步"在自定义流程里不是"静态步骤表的第一格"——预热面板、
缺输入提示等都得问图（``bar_index == 0`` 的那一格）。

⚠️ 刻意**跳过可选节点**：拼版永远是占位详情页（``mapped`` 语义上
不算真正的入口步骤），否则"第一步是拼版"会让预热去建一个占位面板。

##### `stage_at_stack_index(page: int) -> str | None`

``control_stack`` / ``preview_stack`` **页号** → 运行阶段。

与 :meth:`stage_at_index` 是一对（那边是步骤条格序→ 阶段）。
默认流程下两种下标逐值相等，自定义流程下必须分开查。

##### `bar_index_of_node(node_id: str | None) -> int | None`

**节点实例 id** → 它在步骤条上占的那一格（``None`` = 本流程里没有它）。

与 :meth:`bar_index_of_step` 的区别（B 方案，2026-10-17）：同一步骤有
多个节点时，那个方法只能给"第一个"，而调用方要的多半是**具体哪个节点**
的格子（恢复高亮、定位产物、把进度画到对的那一格）。

##### `node_at_index(index: int) -> str | None`

步骤条**格序** → 该格对应的**节点实例 id**（没有节点返回 ``None``）。

B 方案（2026-10-17）：同一步骤可以有多个节点，每个节点各占一格。界面
把这一格对应的节点记成 :attr:`_current_node_id`，随后所有产物/参数
寻址都按它走。

##### `node_of_stage(stage: str) -> str | None`

该运行阶段在**当前上下文**对应的**节点 id**。

判据：当前选中的节点（:attr:`_current_node_id`）属于这个阶段（或其所属
界面格，如 ``detect_submit`` 与 ``detect`` 同格）⇒ 用它；否则退回该阶段的
**主节点**（:meth:`~desktop.steps.bpmn_diagram.FlowDiagram.primary_of`）。

单节点流程下恒等于主节点 ⇒ 产物落点与改造前逐字节一致（零迁移）。
同一步骤有多个节点时，"用户正看着的那个"才是要寻址的那个。

⚠️ 两张映射表来自 :meth:`_rebuild_node_index`（切格时算一次），**不在这里
解析流程图**：本方法被 ``_node_dir`` / ``_node_scope`` / 状态刷新这类
≤200ms 一次的热路径调用，逐次读盘解析 ``flow.bpmn`` 会明显拖慢界面。

##### `node_display_suffix(node_id: str | None) -> str`

节点在界面上的**区分后缀**：同一步骤有多个节点时给「（2）」，否则空串。

用在步骤条标题、日志行、"开始执行"提示这类**人对人**的地方：同一步骤
两个节点都叫「图片去底色」时，用户没法判断刚才跑的是哪个、现在看的是
哪个（这是 B 方案最直接的可用性代价）。

序号口径 = **流程条上的先后**（``_stage_nodes``，bar 序），不是文件声明
顺序：用户看到的顺序才该是 1、2、3——按声明顺序编号会出现"流程图里
第一个节点叫（2）"（用户 2026-10-17 截图里就是这个错位）。

⚠️ **单节点恒为空串**：默认流程与所有现存任务的标题、日志必须与改造前
**逐字一致**（用户习惯与自测都钉着这一点）。

##### `panel_host_of_step(step: str) -> Any`

界面步骤 key → ``control_stack`` 里那一页的宿主控件。

⚠️ **取别的步骤的面板只有这一个入口**（MEMORY「三套下标」）：两个栈是
按 ``FLOW_STAGES + OPTIONAL_STEPS`` 一次建好**固定页数**的，所以
``control_stack.widget(2)`` 恰好是「图片去底色」——那是"静态步骤表
顺序"的性质，**不是**流程图的性质。自定义流程一旦换序、``SPECS``
一旦增删一步，它就读错面板；流程里压根没有那一步时还会**把不在流程
里的面板构造出来**（破坏"谁进去谁才建"，还会读到用户没填过的参数）。

⚠️ 返回 ``Any``：拿到的要么是 ``LazyPanelHost``（惰性宿主，属性转发给
内部面板），要么是真面板本身——调用方一律按鸭子类型用（``peek`` /
``get_args`` / ``apply_args`` …），标成 QWidget 会让这些全变成
「未知属性」。

本流程没有这一步 ⇒ 返回 ``None``，调用方必须自己降级（别再兜一个
"随便哪一步"——那正是界面说 A、执行做 B 的来源）。

``step`` 是**界面步骤 key**（``extract``/``detect``/``rembg``/``print``），
不是运行阶段 key（``detect_submit`` 请传 ``"detect"``）。

##### `current_stage() -> str`

返回当前所处阶段的key（extract/detect/rembg/print/imposition）。

以步骤条高亮下标反查**本任务流程**的槽位表（BPM 驱动：自定义流程
换了顺序/删了节点，这里如实反映）；下标为负时按 0 兜底处理。
「图片拼版」是**可选节点**（``StepSpec.role == "optional"``），
返回它的专用 key：调用方凡是拿这个 key 去 STAGES/STAGE_LABELS/runs
里查的，都必须先挡掉（见 _refresh_stage_views / _apply_control_width
等处的守卫）。

---

## `desktop.pages.taskdetail.page.page_preview`

源码：[`desktop/pages/taskdetail/page/page_preview.py`](../../desktop/pages/taskdetail/page/page_preview.py)

任务详情页的预览刷新：切步骤重装预览、位图释放、聚合起点轮询。

### `class PagePreviewMixin`

预览刷新与阶段位图生命周期。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `release_stage_buffers(stage: str \| None=None) -> None` | 丢掉某一步骤（``None`` = 全部）预览区里**可重建的位图**。 |

##### `release_stage_buffers(stage: str | None=None) -> None`

丢掉某一步骤（``None`` = 全部）预览区里**可重建的位图**。

用户 2026-11-21：「离开拼版页面就释放，其他步骤也一样」。切走之后
的几十~几百 MB 大图与缩略图没人再看，没必要攥着等内存涨到顶。

⚠️ 对照实验开关（2026-11-22）：内存优化（c6e8969）合入当晚起出现
use-after-free（切换任务详情瞬间，Qt6Widgets notify_helper 写已释放
的 QEvent），时间与场景都指向「离开即释放」。设
``GUJI_NO_RELEASE_BUFFERS=1`` 可整体跳过释放路径，用于隔离变量：
关掉后不再崩 ⇒ 释放路径背锅；还崩 ⇒ Qt 6.11.3 自身的 bug。
（跳过只是少省内存，功能不受影响——回来各控件自己会重装。）

只释放位图：页面清单、当前页、勾选、未落盘的版面改动全都不动
（离开前 ``flush_layout_pending`` / ``_flush_param_drafts`` 已补发）。
回来由各控件的 ``restore_buffers`` 或既有的"进步骤刷新"重建。

⚠️ 这些预览控件是**直接构造的实例**，不是 ``LazyPanelHost``，
``getattr`` 探测 ``release_buffers`` 安全——``flush_layout_pending``
那条"禁 getattr"约束针对的是 LazyPanelHost（它的 ``__getattr__``
会把面板顺带建出来），与此无关。

---

## `desktop.pages.taskdetail.page.run_control`

源码：[`desktop/pages/taskdetail/page/run_control.py`](../../desktop/pages/taskdetail/page/run_control.py)

任务详情页的执行控制：执行权占用、防抖、按钮状态。

### `class RunControlMixin`

执行权占用与执行按钮状态。

---

## `desktop.pages.taskdetail.page.stage_state`

源码：[`desktop/pages/taskdetail/page/stage_state.py`](../../desktop/pages/taskdetail/page/stage_state.py)

任务详情页的阶段状态：槽位状态、步骤条刷新、「上游已过期」提示。

### `class StageStateMixin`

阶段状态计算与刷新（步骤条 / 过期提示 / 重新生成提示）。

---

## `desktop.pages.taskdetail.page.stage_switch`

源码：[`desktop/pages/taskdetail/page/stage_switch.py`](../../desktop/pages/taskdetail/page/stage_switch.py)

任务详情页的阶段切换：索引换算、记忆停留、切步骤主入口。

### `class StageSwitchMixin`

阶段切换与「上次停留的步骤」记忆。

---

## `desktop.pages.taskdetail.page.task_switch`

源码：[`desktop/pages/taskdetail/page/task_switch.py`](../../desktop/pages/taskdetail/page/task_switch.py)

任务详情页的任务切换：复位运行态、换源文件、补建副本、返回列表。

### `class TaskSwitchMixin`

任务切换与源文件生命周期（依赖宿主页面提供的界面控件）。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `set_task(task_id: str) -> bool` | 切换当前任务：复位所有阶段面板与运行态，避免跨任务泄漏。 |

##### `set_task(task_id: str) -> bool`

切换当前任务：复位所有阶段面板与运行态，避免跨任务泄漏。

加载任务后先调用各面板 reset_to_default 清掉上一任务手改参数，再清
detect 缓存/运行态引用并刷新清单与预览；防止参数或 run_id 串到新任务。
返回 False = 拒绝切换（任务不存在 / 步骤执行中），调用方应留在原地。

---

## `desktop.pages.taskdetail.page.widget`

源码：[`desktop/pages/taskdetail/page/widget.py`](../../desktop/pages/taskdetail/page/widget.py)

任务详情页的**装配点**：信号、任务级类属性、``__init__``、方向键入口。

由 ``page.py`` 拆出（只搬不改）。其余职责分散在兄弟模块的 Mixin 里：
- task_switch：任务切换、源文件副本补建、返回列表
- nodes：节点索引 / 槽位查询 / 当前阶段
- stage_switch：编辑菜单分派、阶段切换、上次停留
- stage_state：阶段状态与「上游已过期」提示
- run_control：执行权与按钮状态
- page_preview：预览刷新、阶段位图释放、聚合起点轮询
- lifecycle：toast、关窗口、关前补发、worker 收尾
- edit_menu：``can_edit_* / edit_*`` 编辑菜单分派
- constants：模块级常量

⚠️ Signal 必须声明在这个 QWidget 子类里（Mixin 是普通类，声明不了）。

### `class TaskDetailPage(TaskSwitchMixin, NodeIndexMixin, EditMenuMixin, StageSwitchMixin, StageStateMixin, RunControlMixin, PagePreviewMixin, PageLifecycleMixin, StageRunnerMixin, SubmitMixin, RembgLiveMixin, PrintListMixin, ParamDraftMixin, HistoryMixin, DetectMixin, ImpositionMixin, PageListMixin, DetailViewMixin, FlowMixin, ImageEditActionsMixin, QWidget, WorkerHost)`

任务详情页：由多个 Mixin 组合，固定四阶段流程。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(store, parent=None)` | 初始化详情页：建 worker 宿主、清运行态并组装 UI。 |
| `can_edit_download_image() -> bool` | — |
| `edit_download_image() -> None` | — |
| `can_edit_print_image() -> bool` | — |
| `edit_print_image() -> None` | — |
| `navigate_by_arrow(forward: bool) -> bool` | 方向键切换当前步骤的页面（主窗口 ←/→ 转发入口）。 |
| `keyPressEvent(event) -> None` | ←/→ 切换当前步骤的页面（焦点链不消费时兜底到达这里）。 |

##### `__init__(store, parent=None)`

初始化详情页：建 worker 宿主、清运行态并组装 UI。

创建 store 引用与 _init_worker_host 后台线程宿主；初始化全部运行态
字段（task_id/process/run_id/detect_cache 等）为空，再构建界面骨架。

##### `navigate_by_arrow(forward: bool) -> bool`

方向键切换当前步骤的页面（主窗口 ←/→ 转发入口）。

返回是否消费（主窗口据此决定要不要继续处理）。
「焦点在哪里，哪里就切换」：
- 焦点在**输入类控件**上时不抢（`_ARROW_OCCUPIED` 表——参数输入区
  的方向键移光标/改值，用户 18:30 明确那里不需要切换）；
- 焦点在预览弹窗里则由弹窗自己的窗口级 QShortcut 接管；
- 四个步骤的主预览都支持（移动缩略图条当前行，联动预览刷新）。

---

## `desktop.pages.taskdetail.params_draft`

源码：[`desktop/pages/taskdetail/params_draft.py`](../../desktop/pages/taskdetail/params_draft.py)

任务详情页的「参数暂存」：用户改过、但还没执行的阶段参数，切走也还在。

问题：进入某阶段时表单按**最近一次执行参数**回填（``history.py``）。用户改完
参数却没执行就切阶段、切任务或关程序，改动全丢——再回来看到的还是上一次执行
的值，等于白调一遍（尤其第四步参数多）。

做法：
- 面板把"用户改了参数"通过 ``StagePanel.param_edited`` 报上来（程序化回填由
  面板自己的 ``_applying`` 挡住，不会误报）；
- 这里按 400ms 防抖写 ``tasks/<任务号>/drafts/<阶段>.json``（``store.DraftMixin``）；
- 进入阶段回填时的优先级是 **暂存 > 最近一次执行参数 > 内置默认**，
  实现在 ``HistoryMixin._restore_stage_params``。

为什么参数非法时不覆盖暂存：颜色/边距是逐字符输入的，"0,0" 这种半截状态
``get_args()`` 会抛 ValueError；此时保留上一份**有效**暂存，比写进去一份
用不了的值更合理（面板本来也会在说明行提示参数不合法）。

### `class ParamDraftMixin`

依赖宿主提供：store、task_id、control_stack。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `save_stage_draft(index: int, node_id: str \| None=None) -> bool` | 暂存某阶段当前表单值；参数非法/没有任务时返回 False（不覆盖旧暂存）。 |

##### `save_stage_draft(index: int, node_id: str | None=None) -> bool`

暂存某阶段当前表单值；参数非法/没有任务时返回 False（不覆盖旧暂存）。

⚠️ ``index`` 是 **control_stack 的页号**（不是步骤条格序）。暂存按
**运行阶段 key + 节点**落盘，所以页号→阶段要走槽位表的反查；自定义
流程换了顺序后，页号 N 不再固定等于 ``STAGES[N]``。

``node_id`` 缺省 = 当前节点（:meth:`current_node`）：同一页上的多个
节点各有自己的暂存文件（``drafts/<阶段>~<节点>.json``）。

---

## `desktop.pages.taskdetail.preview`

源码：[`desktop/pages/taskdetail/preview.py`](../../desktop/pages/taskdetail/preview.py)

「任务详情」预览窗：**非模态**、直接复用详情页（用户 2026-11-17）。

## 为什么要有它

聚合任务创建页的成员表格里点「详情」，原来会**跳走**到该子任务的详情页
（壳层切路由）——创建到一半的表单就看不见了，回来还得重进创建页。

用户原话：

    「详情按钮点击，不再跳转，而是弹窗显示任务详情信息，这个弹窗要宽一些，
     直接复用任务详情页，详情弹窗不阻塞页面操作其他内容，不会发出当当当声音」

所以这里就是一个**普通窗口** + 一个 ``TaskDetailPage`` 实例：

- **绝不 ``exec()`` / ``setModal(True)``**：模态窗会挡住创建页，且"点到被模态
  阻塞的父窗口"时 Windows 会「当当当」响（项目里踩过，见 ``confirm_dialog``
  那条纪律）。这里 ``setModal(False)`` + ``show()``，创建页照常能点。
- **宽**：按屏幕可用区的 92% 开窗（上限 1600×1000），详情页本来就是宽布局
  （左控制列 + 右预览），窄了四处挤。
- **复用而不是重画**：里面就是真的 :class:`TaskDetailPage`，步骤条/预览/
  历史/执行按钮全在；只是把「查看 / 编辑流程」收起来（那要靠壳层切二级页，
  预览窗没有壳层），把页头「←」的含义改成"关闭预览"。
- 关窗时按"返回"的同一套口径释放（停检测、落暂存、关共享 PDF 缓存）——直接
  销毁可能撞上正在跑的 worker，所以只在**没有步骤在跑**时走这条清理。

### 模块常量

| 名称 | 值 |
| --- | --- |
| SCREEN_RATIO | `0.92` |

### `class TaskPreviewDialog(QDialog)`

非模态的任务详情预览窗（一个任务一个窗口）。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(store, task_id: str, parent=None)` | — |
| `closeEvent(event) -> None` | 关窗＝离开这个任务：没在跑步骤时按详情页「返回」的口径释放资源。 |

---

## `desktop.pages.taskdetail.print_list`

源码：[`desktop/pages/taskdetail/print_list/__init__.py`](../../desktop/pages/taskdetail/print_list/__init__.py)

任务详情页的第四步（print）列表控制器：条目规划、排序持久化、插入、下载。

2026-11-22 起由单文件拆成子包，对外导入路径
``desktop.pages.taskdetail.print_list`` 与名字完全不变。

### `class PrintListMixin(PrintThumbsMixin, PrintEntriesMixin, PrintManageMixin, PrintPdfMixin)`

依赖宿主页面提供的属性：store/task_id、print_preview、log_view、
_toast()。

---

## `desktop.pages.taskdetail.print_list.constants`

源码：[`desktop/pages/taskdetail/print_list/constants.py`](../../desktop/pages/taskdetail/print_list/constants.py)

print_list 子包共享常量（从原 ``print_list.py`` 拆出）。

### 模块常量

| 名称 | 值 |
| --- | --- |
| PRINT_WARM_DELAY_MS | `200` |

---

## `desktop.pages.taskdetail.print_list.entries`

源码：[`desktop/pages/taskdetail/print_list/entries.py`](../../desktop/pages/taskdetail/print_list/entries.py)

待打印条目的规划与顺序持久化（从原 ``print_list.py`` 拆出）。

### `class PrintEntriesMixin(PrintListHost)`

条目规划（``plan_print_entries``）与 ``print.json`` 落盘。

---

## `desktop.pages.taskdetail.print_list.manage`

源码：[`desktop/pages/taskdetail/print_list/manage.py`](../../desktop/pages/taskdetail/print_list/manage.py)

「管理图片」与「插入图片」弹窗（从原 ``print_list.py`` 拆出）。

### `class PrintManageMixin(PrintListHost)`

管理/插入图片对话框、改名与批量插入后的落盘。

---

## `desktop.pages.taskdetail.print_list.pdf`

源码：[`desktop/pages/taskdetail/print_list/pdf.py`](../../desktop/pages/taskdetail/print_list/pdf.py)

已生成 PDF 的定位、下载与导出打印（从原 ``print_list.py`` 拆出）。

### `class PrintPdfMixin(PrintListHost)`

PDF 路径解析、旧数据判定、另存与逐页导出。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `print_source_stage() -> str` | 第四步**当前**的取图来源阶段 key（``rembg`` 或 ``imposition``）。 |
| `can_delete_selected_print() -> bool` | 顶部菜单「编辑 → 删除选中」的启用判据：正在第四步且有选中项。 |
| `delete_selected_print() -> None` | 顶部菜单「编辑 → 删除选中」：删掉缩略图条里选中的待打印图。 |

##### `print_source_stage() -> str`

第四步**当前**的取图来源阶段 key（``rembg`` 或 ``imposition``）。

⚠️ 与 :meth:`print_source_dir` 同源：那边取路径、这边取 key，都走
``ports.print_pages_supplier(imposition_active())`` 这一次判定——
"PDF 是从哪儿取的"只有一个答案，不许两处各判一次。

---

## `desktop.pages.taskdetail.print_list.thumbs`

源码：[`desktop/pages/taskdetail/print_list/thumbs.py`](../../desktop/pages/taskdetail/print_list/thumbs.py)

待打印图的缩略图供给与预热（从原 ``print_list.py`` 拆出）。

### `class PrintThumbsMixin(PrintListHost)`

缩略图缓存键、预热节流与失效重刷。

---

## `desktop.pages.taskdetail.rembg_live`

源码：[`desktop/pages/taskdetail/rembg_live.py`](../../desktop/pages/taskdetail/rembg_live.py)

第三步「图片去底色」的**实时调整**控制器（单页、算完立刻替换这一页）。

用户改 offset / type / 印章等参数或翻页时，**只重算当前页**并立刻上屏，不必等
「图片去底色」全量任务。

⚠️ 2026-12-12 语义再定（用户口径，取代 2026-11-04 那版）。分界是**本步跑成功
过没有**，因为下游只有两种状态：还没输入、或者已经有成品。

1. **本步已经成功执行过**（``stages/rembg`` 里有全量成品）⇒ 单张调整就是
   "更新这一页的成品"：直接覆盖 ``stages/rembg[~节点]/<页名>.png``，顺手刷新
   第四步缩略图与 ``rembg_methods`` 侧车。切到下一步/拼版**看到的就是新图**
   （2026-12-12 用户报障：以前只写草稿，下游仍是旧成品）。此时
   ``preview/rembg`` 不再参与显示。
2. **还没跑成功过** ⇒ 仍旧只写草稿 ``tasks/<任务号>/preview/rembg[~节点]/``
   （见 ``store.rembg_preview_dir``）：那时下游本来就没有输入，不该冒出半套
   "没人执行过"的图，也不能让预览覆盖上一轮成品（上一轮不存在，但规则统一）。

落点判据唯一实现在 :meth:`RembgLiveMixin._live_output_dir`，查看器的
``preview_dir`` 入参也用同一判据（``page_preview``），两处不许各写一套。

与「图片去底色 / 更新图片去底色」的分工：那个是全量，开始前会清空预览草稿与
单页台账（:meth:`RembgLiveMixin._drop_live_results`）；这里只算**当前这一页**。

「这份参数算过了没有」有**两份台账**（缺一不可）：

- ``_live_done``：本会话内存表，收单即记；
- ``rembg_live_params[~节点].json``（:mod:`desktop.store`）：跨会话的那份。

翻页时先查这两份，再退到"上次全量执行的参数"（``_formal_snapshot_for``）；
只有都对不上、或盘上根本没有这一页的结果，才真的重算——**参数没变就不该二次
去底色**（用户 2026-12-12：切图时中间那块不许再闪、也不许白等一遍）。

### `class RembgLiveMixin`

依赖宿主页面提供：store / task_id / process / rembg_viewer /
current_stage() / current_node() / node_of_stage() / run_worker /
_latest_success_run() / panel_host_of_step() / imposition_effective() /
_rembg_stage_completed() / _refresh_stale_notices()。

---

## `desktop.pages.taskdetail.runner.finish`

源码：[`desktop/pages/taskdetail/runner/finish.py`](../../desktop/pages/taskdetail/runner/finish.py)

阶段收尾：识别结果、写 runs.json、刷新状态与提示。

### `class StageFinishMixin`

阶段收尾（含看门狗兜底）。

---

## `desktop.pages.taskdetail.runner.launch`

源码：[`desktop/pages/taskdetail/runner/launch.py`](../../desktop/pages/taskdetail/runner/launch.py)

阶段执行入口：执行权校验、输入就绪判定。

### `class StageLaunchMixin`

阶段执行入口（run_stage）与输入就绪判据。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `run_stage(resume: bool=False) -> None` | 启动当前阶段的 worker 子进程（带执行权守卫，防连点起两个）。 |

##### `run_stage(resume: bool=False) -> None`

启动当前阶段的 worker 子进程（带执行权守卫，防连点起两个）。

⚠️ 守卫必须包在**最外层**：下面要做参数校验、effects 组装、写运行配置，
这些都是同步重活，做完才 ``QProcess.start()``。若只在 start 之前判断
``self.process``，那段时间它还是 None，连点第二下就能再起一个 worker，
两个 torch 同时加载、同时写同一批输出目录。

守卫由 :meth:`TaskDetailPage._acquire_run` 提供（受理标记 + 防抖窗口）；
真正干活的是 :meth:`_run_stage_unchecked`。

⚠️ 「图片拼版」伪步骤没有可执行内容（占位详情页，执行按钮组处于
隐藏态）；这里再挡一道，防自动化/快捷路径绕过可见性直接触发。

---

## `desktop.pages.taskdetail.runner.process_io`

源码：[`desktop/pages/taskdetail/runner/process_io.py`](../../desktop/pages/taskdetail/runner/process_io.py)

阶段子进程的启动、日志标签、输出路径与取消。

### `class StageProcessMixin`

子进程传输层接线：启动、输出路径、取消。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `cancel_stage() -> None` | 中断正在执行的阶段：先落 cancelled 再 kill 子进程。 |

##### `cancel_stage() -> None`

中断正在执行的阶段：先落 cancelled 再 kill 子进程。

先立即把运行记录置为 cancelled——防止进程被强杀来不及回调时状态永远
停留 running（重启后按钮状态错乱）；随后置 cancel_requested 并 kill。

---

## `desktop.pages.taskdetail.runner.progress_ui`

源码：[`desktop/pages/taskdetail/runner/progress_ui.py`](../../desktop/pages/taskdetail/runner/progress_ui.py)

阶段执行的进度/日志界面节流器。

### `class ProgressUiMixin`

进度与日志的界面刷新节流。

---

## `desktop.pages.taskdetail.runner.stage_exec`

源码：[`desktop/pages/taskdetail/runner/stage_exec.py`](../../desktop/pages/taskdetail/runner/stage_exec.py)

一次完整阶段执行：参数校验、effects 组装、写运行配置并起进程。

### `class StageExecMixin`

真正执行一个阶段（不含执行权守卫）。

---

## `desktop.pages.taskdetail.runner.widget`

源码：[`desktop/pages/taskdetail/runner/widget.py`](../../desktop/pages/taskdetail/runner/widget.py)

阶段执行的装配点（由 ``runner.py`` 拆出，只搬不改）。

- progress_ui：进度/日志/统计的界面节流器
- launch：run_stage 入口与输入就绪判据
- stage_exec：一次完整阶段执行（参数校验 / effects / 写运行配置）
- process_io：启动子进程、输出落点、取消与暂存回收
- worker_events：worker 事件消费（stdout/progress/page_done）
- worker_output：尺寸/页框落盘、统计刷新、stderr 错误采集
- finish：收尾（runs.json 落盘、结果识别、后续状态）
- constants：``STATUS_LABELS``

### `class StageRunnerMixin(ProgressUiMixin, StageLaunchMixin, StageExecMixin, StageProcessMixin, WorkerEventsMixin, WorkerOutputMixin, StageFinishMixin)`

阶段执行（worker 子进程编排）。

---

## `desktop.pages.taskdetail.runner.worker_events`

源码：[`desktop/pages/taskdetail/runner/worker_events.py`](../../desktop/pages/taskdetail/runner/worker_events.py)

worker 事件消费：stdout 半行缓冲、progress / page_done、去底色反馈。

### `class WorkerEventsMixin`

worker 事件消费。

---

## `desktop.pages.taskdetail.runner.worker_output`

源码：[`desktop/pages/taskdetail/runner/worker_output.py`](../../desktop/pages/taskdetail/runner/worker_output.py)

worker 输出的落盘与错误采集：页面尺寸/检测框攒批、统计刷新、stderr。

### `class WorkerOutputMixin`

输出落盘与错误采集。

---

## `desktop.pages.taskdetail.submit`

源码：[`desktop/pages/taskdetail/submit.py`](../../desktop/pages/taskdetail/submit.py)

任务详情页的「提交本次任务」控制器（第二步「检测版框」专用）。

2026-10-22 口径（用户）：

> 检测版框……增加「提交本次任务」，图片按照检测框切割处理。提交任务，本步骤
> 才算是执行完毕，才能转入下一阶段。
>
> 去底色步骤……「生成预览」改成「执行去底色」，直接去底色到 rembg，
> 不再需要预览了。

于是「两个动作」的步骤只剩**一个**：

==========================  ==========================  ==========================
步骤                         第一个动作（主按钮）          第二个动作（提交）
==========================  ==========================  ==========================
检测版框                    「检测版框」：只出框        「提交本次任务」：逐框裁图 → stages/detect
==========================  ==========================  ==========================

⚠️ 2026-11-16 起第二步有两种**识别方式**（「自动识别 / 人工标注」，见
``components/panels/detect_panel.py``）：人工标注**不调 YOLO**，框全靠用户画，
所以「检测」那次运行可能压根不存在——提交的门槛与版本判定都按方式分岔
（人工标注只比"提交之后有没有动过框"），并且提交前会先查一遍有没有漏标注的页
（用户 2026-11-16 第 4 条）。

去底色**只有一个动作**（「执行去底色」直接落 ``stages/rembg``），不再有提交
按钮/版本状态机，也没有预览目录。本模块负责：
- ``run_submit``              ：提交按钮入口（当前固定分发到检测提交）；
- ``run_detect_submit``       ：检测框 → 逐框裁图；
- ``_update_submit_button``   ：按钮状态/提示。

### 模块常量

| 名称 | 值 |
| --- | --- |
| SUBMIT_TEXT | `"分割图片"` |
| MISSING_LABEL_PREVIEW | `12` |

### `class SubmitMixin`

依赖宿主页面提供的属性：store/task_id/source_path、process、
control_stack、submit_button/submit_hint、log_view、_toast()。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `run_submit() -> None` | 「提交本次任务」按钮入口：当前只有第二步有提交动作。 |
| `run_detect_submit() -> None` | 第二步提交：把版框逐框裁成下一步要的图 → ``stages/detect``。 |

##### `run_detect_submit() -> None`

第二步提交：把版框逐框裁成下一步要的图 → ``stages/detect``。

自动识别：前提是最近一次「检测版框」成功（没检测就没框可裁）。
人工标注：没有那次运行，框是用户自己画的 ⇒ 只要求页面清单非空，
且提交前先查一遍**有没有漏标注的页**（用户 2026-11-16 第 4 条）。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `detect_ready_for_submit(state: dict \| None) -> bool` | 「检测版框」的结果能不能拿来「分割图片」。 |
| `missing_labels_message(labels) -> str` | 漏标注提示的**正文**（纯函数：页数/页码怎么折都在这里，便于自测钉住）。 |
| `confirm_missing_labels(parent, labels) -> bool` | 「还有页面没有标注」的二次确认 → ``True`` 表示**执行任务**。 |

#### `detect_ready_for_submit(state: dict | None) -> bool`

「检测版框」的结果能不能拿来「分割图片」。

判据是**成功过**（``completed``），不是"最近一次运行成功"：二次执行
「检测版框」中途被终止（或失败）并不会抹掉之前那次成功产出的框——
用户 2026-12-16 现场：「之前检测成功过，所以可以显示分割图片按钮」。
``completed`` 是 ``node_states`` / ``stage_states`` 的历史口径（重试失败/
中断不翻案），与步骤条打勾同一判据。

#### `missing_labels_message(labels) -> str`

漏标注提示的**正文**（纯函数：页数/页码怎么折都在这里，便于自测钉住）。

``labels`` 是页码展示文案（``"7"`` / ``"12"``）而不是文件名——
用户看的是页码，不是 ``0007.png``。

#### `confirm_missing_labels(parent, labels) -> bool`

「还有页面没有标注」的二次确认 → ``True`` 表示**执行任务**。

⚠️ 必须用真窗口底座的 ``ConfirmDialog``（``desktop/ui/confirm_dialog.py``）：
qfluent 的 ``MessageBox`` 是主窗口里的**子控件遮罩层**，点按钮会"当当"响
且可能根本不生效（用户 2026-10-26 报过两次）。
⚠️ 延迟导入：本模块在纯逻辑自测里也要能导入，不想连带 Qt 控件一起拉起来。

---

## `desktop.pages.taskdetail.view`

源码：[`desktop/pages/taskdetail/view/__init__.py`](../../desktop/pages/taskdetail/view/__init__.py)

任务详情页的视图构建：头部/步骤条/预览区/控制列/日志的 UI 组装。

只做控件创建与信号连接，业务动作全部委托给宿主页面的其他 Mixin。

视觉结构（自上而下）：
1. 页头卡片：返回 + 任务名（含任务编号）+ 源文件标签 + 流程编辑 + 选 PDF +
   插入图片/文件夹；
2. 步骤条卡片：四步流程与状态；
3. 主体：左侧预览卡片（自适应）+ 右侧参数卡片（固定宽度区间）；
4. 底部：执行日志状态条（常驻一行，点击唤出不挤压布局的日志浮层），
   ���**最右端是「打开任务数据目录」**（用户 2026-10-06 从页头移来）。

### `class DetailViewMixin(DetailHeaderMixin, DetailStepBarMixin, DetailPreviewMixin, DetailPanelsMixin, DetailControlsMixin)`

依赖宿主页面提供的方法：_on_back、_select_stage、各预览联动槽、
current_stage()、_update_run_buttons() 等。

---

## `desktop.pages.taskdetail.view.controls`

源码：[`desktop/pages/taskdetail/view/controls.py`](../../desktop/pages/taskdetail/view/controls.py)

执行记录、运行按钮与右侧面板宽度（从原 ``view.py`` 拆出）。

### `class DetailControlsMixin(DetailViewHost)`

执行记录下拉、运行/下载按钮与面板宽度区间。

---

## `desktop.pages.taskdetail.view.header`

源码：[`desktop/pages/taskdetail/view/header.py`](../../desktop/pages/taskdetail/view/header.py)

页头组装、任务改名与 Esc 取消（从原 ``view.py`` 拆出）。

### `class DetailHeaderMixin(DetailViewHost)`

页头卡片、根布局与任务名行内编辑。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `eventFilter(watched, event) -> bool` | 任务名输入框里按 Esc = 放弃编辑（不改盘上）。 |

##### `eventFilter(watched, event) -> bool`

任务名输入框里按 Esc = 放弃编辑（不改盘上）。

⚠️ ``return False`` 而不是 ``super().eventFilter(...)``：本类是
Mixin，``super()`` 后面未必有实现 ``eventFilter`` 的类（对象默认
没有这个方法）⇒ 调 ``super().eventFilter`` 会 AttributeError。
返回 False = "不拦截，事件照常交给控件"，正是我们要的。

---

## `desktop.pages.taskdetail.view.lazy_host`

源码：[`desktop/pages/taskdetail/view/lazy_host.py`](../../desktop/pages/taskdetail/view/lazy_host.py)

阶段面板的惰性宿主 ``LazyPanelHost``（从原 ``view.py`` 拆出）。

### `class LazyPanelHost(QWidget)`

阶段面板的**惰性宿主**：真正被取用时才构造内部面板。

为什么需要：详情页一进来停在第一步，而第四步的 ``PrintPanel`` 构造要
~128 ms（占整个详情页构造的**一半**——它那张参数表单 ``build_form`` 单项
就 106 ms）。用户可能从头到尾都不点第四步，却每次进详情页都在为它买单。

属性访问一律转发给内部面板，所以 ``control_stack.widget(3).get_args()``
这类既有写法照常工作。Qt 自己的 ``sizeHint`` / ``paintEvent`` 等由 C++
层调用，**不走 Python 的 __getattr__**，不会误触发构造。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(factory: Callable[[], QWidget], hooks=(), parent=None)` | factory() 造真面板；hooks 是"内部面板构造完成"后的回调（接线用）。 |
| `add_created_hook(fn) -> None` | 注册"内部面板构造完成"回调；**若已构造则立刻执行**。 |
| `peek() -> QWidget \| None` | **不触发构造**地看内部面板；尚未构造时返回 None。 |
| `panel() -> QWidget` | 内部真面板，首次访问时构造（并把挂着的回调全部执行一遍）。 |

##### `add_created_hook(fn) -> None`

注册"内部面板构造完成"回调；**若已构造则立刻执行**。

⚠️ 必须支持挂多个回调：视图层要接预览刷新、暂存层要接 param_edited，
它们分属不同 Mixin，各自只知道自己的接线，不能互相覆盖。

---

## `desktop.pages.taskdetail.view.panels`

源码：[`desktop/pages/taskdetail/view/panels.py`](../../desktop/pages/taskdetail/view/panels.py)

右侧控制卡片、面板接线与第四步参数联动（从原 ``view.py`` 拆出）。

### `class DetailPanelsMixin(DetailViewHost)`

控制列、惰性面板接线、YOLO 卡片与打印参数回填。

---

## `desktop.pages.taskdetail.view.previews`

源码：[`desktop/pages/taskdetail/view/previews.py`](../../desktop/pages/taskdetail/view/previews.py)

左侧预览栈与拼版预览的组装（从原 ``view.py`` 拆出）。

### `class DetailPreviewMixin(DetailViewHost)`

四步预览控件与拼版伪步骤的画布。

---

## `desktop.pages.taskdetail.view.step_bar`

源码：[`desktop/pages/taskdetail/view/step_bar.py`](../../desktop/pages/taskdetail/view/step_bar.py)

步骤条构建与按流程重建（从原 ``view.py`` 拆出）。

### `class DetailStepBarMixin(DetailViewHost)`

步骤条的槽位快照、标题序数与重建。

---

## `desktop.pages.taskflow.page`

源码：[`desktop/pages/taskflow/page.py`](../../desktop/pages/taskflow/page.py)

**任务流程编辑**二级页面（详情页页头「查看 / 编辑流程」进入）。

用户 2026-10-06：

> 任务流程可以在任务详情中提供编辑按钮，随时进入任务 bpm 编辑页面

⚠️ 原来是 :class:`~desktop.components.flow_dialog.FlowDialog` 模态弹窗。
既然「创建任务」已经改成二级页面，流程编辑也该有自己的页面——否则详情页里
点一下按钮又被弹窗盖住，而弹窗里再套编辑器就是第三层（历史上三个弹窗都出过
"关不掉/盖住下面"的问题，见 ``docs/tasks/bpm.md`` 的坑 7）。

## 与弹窗版的差别

``FlowPanel`` 多了两个开关（``embedded`` / ``close_window``）：

- 本页**不用** ``embedded``（页面自己会摆标题，所以让面板保留自己的），
- 但必须 ``close_window=False``：面板默认会 ``self.window().close()``，而
  ``self.window()`` 在这里就是**本页**——点「保存流程」会把整页关没。改成
  听 :attr:`~desktop.components.flow_dialog.FlowPanel.done` 信号自己切页。

## 保存去哪

:attr:`flow_saved` 发出任务号，壳层据此回详情页并**重新加载**（流程图换了，
步骤条/槽位/取图来源都要按新图重排）。

## 聚合任务（用户 2026-11-18）

> 聚合任务 0025，详情页面右上角有个详情流程入口，进入流程入口，现在显示的
> 是常规任务流程，应当显示聚合任务的子任务相关信息，跟创建聚合任务时候一样

同一个入口进来看的东西按 ``record["kind"]`` 分流：

- 普通任务 ⇒ 只有流程画布（本页原来的样子）；
- 聚合任务 ⇒ **聚合面板**（``AggregateCreatePanel(inspect=True)``）：子任务
  表格（各自已完成的节点）+ 起始节点 + 派生流程，与创建聚合任务时同一套
  控件、同一套文案。成员**只读**（改成员集合＝重建聚合任务），**起始节点
  可改**；画布仍可编辑，保存落 ``flow.bpmn``（与普通任务同一条落盘路径）。
- ⚠️ 改了起始节点再保存流程 ⇒ 先弹确认（用户 2026-11-18）：「起始节点丢失、
  聚合任务之前历史处理数据都丢失」。确认后：record 的 ``member_stage`` 一起
  改（:meth:`store.tasks.TaskStore.set_aggregate_start`）、发
  :attr:`aggregate_start_changed` 让壳层**按新起点重新汇集**（旧数据被覆盖，
  这正是"历史数据作废"的落地方式）；取消则不落盘、留在本页。

### 模块常量

| 名称 | 值 |
| --- | --- |
| ROUTE_FLOW | `"flow"` |

### `class TaskFlowPage(QWidget)`

任务流程页：整页就是编辑器 + 返回/保存（聚合任务换成聚合面板）。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(store, parent=None)` | — |
| `open_task(task_id: str) -> bool` | 打开某个任务的流程页。任务号无效/流程读不出返回 ``False``。 |

##### `open_task(task_id: str) -> bool`

打开某个任务的流程页。任务号无效/流程读不出返回 ``False``。

⚠️ 每次进来都**重新读盘**（不缓存）：用户在别处改过流程（比如在创建
任务页编的）时，进本页看到的必须是当前那一份。

⚠️ **聚合任务走另一套界面**（用户 2026-11-18）：不是"光一张流程图"，
而是和创建聚合任务时一样的聚合面板（子任务表格 + 起始节点 + 流程）。

---

## `desktop.pages.tasklist.page.constants`

源码：[`desktop/pages/tasklist/page/constants.py`](../../desktop/pages/tasklist/page/constants.py)

任务列表页的文案常量。

### 模块常量

| 名称 | 值 |
| --- | --- |
| HEADER_SUBTITLE | `"创建任务后按流程节点依次处理"` |

---

## `desktop.pages.tasklist.page.importing`

源码：[`desktop/pages/tasklist/page/importing.py`](../../desktop/pages/tasklist/page/importing.py)

创建任务（指纹 / 查重 / 建任务 / 后台导入）与删除任务。

### `class TaskListImportMixin`

从「创建任务」到后台复制/缩略图，以及删除任务。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `import_pdf() -> None` | 「创建任务」入口：**切到创建任务页**（不再弹模态窗）。 |
| `start_create(path: str, name: str, diagram) -> None` | 创建任务页提交了 → 走**既有**的指纹/查重/建任务链路。 |
| `delete_task(task_id: str) -> None` | 删除指定任务及其全部中间产物（带确认弹窗）。 |
| `start_create_aggregate(members: list, member_stages: list, name: str, diagram) -> None` | 聚合任务提交了 → 建聚合任务（不走指纹/查重：聚合任务不吃源文件）。 |

##### `import_pdf() -> None`

「创建任务」入口：**切到创建任务页**（不再弹模态窗）。

用户 2026-10-06：「创建任务不再是弹窗，而是进入二级页面」。本方法只
发信号，真正切页由壳层做（列表页不认识壳层）。

##### `start_create(path: str, name: str, diagram) -> None`

创建任务页提交了 → 走**既有**的指纹/查重/建任务链路。

⚠️ 这一页只负责收集输入（PDF、任务名、流程图），指纹计算、查重确认、
预热详情页都还在这里（逻辑一字未改）——创建页重做一遍只会引入两套
指纹/查重逻辑，那种重复历史上已经出过 bug。

:param path: PDF 路径；**空串 = 还没选 PDF**（用户 2026-10-06
    「PDF 输入不是必须的」）。这时**跳过整个指纹/查重链路**直接建
    任务：没有文件就无从算指纹，无从查重。空壳任务建好后进详情页，
    那边有补选 PDF 的入口。
:param diagram: 流程图（``None`` = 没编辑过，用默认流程模板字节拷贝；
    用户 2026-11-17 起"是否自定义"不再单独传——流程恒可编辑，
    编辑保存过才传图）

##### `delete_task(task_id: str) -> None`

删除指定任务及其全部中间产物（带确认弹窗）。

任务不存在时直接返回；否则弹确认框，确认后删库并刷新列表与提示。

##### `start_create_aggregate(members: list, member_stages: list, name: str, diagram) -> None`

聚合任务提交了 → 建聚合任务（不走指纹/查重：聚合任务不吃源文件）。

``member_stages`` 与成员对齐（创建页 2026-11-17 本轮：全体共用
一个起始节点，所以值都相同；老口径允许逐成员不同）；store 落库时取
清单里最早的作 ``member_stage`` 并从它派生流程。成员不存在 / 节点
非法时 ``store.create_aggregate_task`` 抛 ``ValueError``——这里 toast
说清原因留在创建页，不崩。

---

## `desktop.pages.tasklist.page.rows`

源码：[`desktop/pages/tasklist/page/rows.py`](../../desktop/pages/tasklist/page/rows.py)

任务列表页的数据刷新、过滤与分页渲染。

### `class TaskListRowsMixin`

从 store 读全量行并渲染当前页（搜索只重渲染，不读盘）。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `refresh() -> None` | 刷新任务行：**读盘放后台线程**，读完回主线程渲染。 |
| `focus_task(task_id: str) -> bool` | 翻到任务所在页并选中它；不在当前过滤结果里则返回 False。 |

##### `refresh() -> None`

刷新任务行：**读盘放后台线程**，读完回主线程渲染。

⚠️ 读盘不能占着 UI 线程：这里要遍历全部任务、逐个读它的 runs.json
（任务一多就是几十次文件 IO），同步做会把已经画出来的窗口卡住。行的
组装挪进了 ``TaskRowsWorker``，结果走 ``_on_rows_ready`` 回来渲染。

⚠️ 每次刷新带一个**代际令牌**：连续调用（导入任务后紧跟着又刷新）会让
多个 worker 并发跑，先发的可能后回来，把新数据盖成旧的——只认最后
一次发出的那个令牌，其余结果直接丢弃。

##### `focus_task(task_id: str) -> bool`

翻到任务所在页并选中它；不在当前过滤结果里则返回 False。

⚠️ 分页后不能直接用 ``table.select_task``：任务可能不在当前页，
表格里根本没有那一行。要先按**过滤后**的下标算出页码、切过去，
再在表格里选中。

---

## `desktop.pages.tasklist.page.view`

源码：[`desktop/pages/tasklist/page/view.py`](../../desktop/pages/tasklist/page/view.py)

任务列表页的视图组装：页头 / 搜索条 / 表格与空状态 / 底栏 / toast。

### `class TaskListViewMixin`

页头、搜索条、内容区、底栏与 toast 的构建。

---

## `desktop.pages.tasklist.page.widget`

源码：[`desktop/pages/tasklist/page/widget.py`](../../desktop/pages/tasklist/page/widget.py)

任务管理页：表格列表 + **创建任务**（弹窗选流程与PDF → 算指纹查重 → 建任务）。

本文件只保留页面骨架（信号、构造、收尾），其余职责按功能分文件
（均位于 desktop/pages/tasklist/page/）：
- view.TaskListViewMixin   页头 / 搜索条 / 表格与空状态 / 底栏 / toast
- rows.TaskListRowsMixin   数据刷新、过滤与分页渲染
- importing.TaskListImportMixin 创建任务（指纹/查重/建任务/后台导入）、
  聚合任务汇集与删除

### `class TaskListPage(TaskListViewMixin, TaskListRowsMixin, TaskListImportMixin, QWidget, WorkerHost)`

任务管理页：搜索 + 分页的任务列表，支持导入 PDF 与删除。

数据流是单向的：``refresh()`` 从 store 读出**全量**行并缓存，
``_render()`` 负责「按关键词过滤 → 分页切片 → 填表」。搜索框只触发
``_render()``（不再读盘），所以打字时不会每次都去扫一遍任务目录。

含表格/空状态二选一的内容区。导入刻意分两段：**主线程**只做「算指纹 →
查重 → 确认 → 建任务 → 刷新列表」（毫秒级，用户立刻看到新行）；**后台**
串行做「复制源文件 + 生成整本缩略图」，且等列表画完才开工，期间挂一条
「正在导入」提示条。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(store: TaskStore, parent=None)` | 初始化页面：构建 UI、绑定信号并刷新首次列表。 |
| `shutdown_workers() -> None` | 关程序前的收尾：先停导入后台队列（复制/缩略图），再走基类线程。 |

##### `__init__(store: TaskStore, parent=None)`

初始化页面：构建 UI、绑定信号并刷新首次列表。

parent 一般为 MainWindow；会创建 store 引用与导入按钮状态占位，
随后调用 refresh 重建表格与空状态。

---

## `desktop.services.aggregate_ingest`

源码：[`desktop/services/aggregate_ingest.py`](../../desktop/services/aggregate_ingest.py)

**聚合任务**的成员产物汇集：把成员任务在**起始节点**上的「输入 + 产出」
按成员顺序复制进聚合任务自己的任务目录。

## 用户口径（2026-11-18 晚，统一模型）

> 比如选择子任务节点 x，那么默认 x 的输入做了聚合开始节点的输入，x 的输出
> 作为聚合开始节点的输出。

起始节点 X 是对成员在 X 这一步「做过的活」的**整体回放**：

1. **X 的输入**（成员侧该节点的上游产物）→ 复制进聚合任务 X 节点的输入目录
   （``stages/input/``）——页清单指向它，起点页面上显示的就是这些图；
2. **X 的产出**（成员在这一步生成的结果）→ 复制进聚合任务 X 节点的产出目录，
   起点视为**已完成**（写一条合成的 runs 记录），下游能直接跑。

一个聚合任务在创建之后立刻拥有三样东西：

1. **起点节点的输入与产出**（``stages/input`` + ``stages/extract`` /
   ``stages/detect`` / ``stages/rembg`` / ``stages/imposition``）；
2. **配套的派生数据**：``pages.json``（页集合，指向**起点输入**——
   ``extract`` / ``imposition`` 例外，见下）、``sizes.json``（逐页像素尺寸）、
   ``boxes.json``（检测框，起点是检测时）、``drafts/imposition.json``
   （拼版版面，起点是拼版时）；
3. **两个例外**：
   - ``extract``：它的输入是成员的**源 PDF**——PDF 不搬（"输入源没有 PDF"），
     只搬产出；页面只读显示汇集来的图（不能现场提取）；
   - ``print``：它的**输出是聚合任务自己生成的 PDF**，不是成员的输出
     （"输出的话是聚合任务的输出，不是子任务的输出"）——创建时**不合并**
     成员 PDF、起点**不记已完成**；汇集只搬成员的印刷取图（拼版生效取
     拼版成品、否则取去底色成品）当输入，用户在聚合任务里点「PDF排版」
     现场生成 ``print.pdf``。

## 页名与顺序：``001_1.jpg``

成员各自的页名都是 ``1.jpg`` / ``10-l.jpg`` 这种**本任务内唯一**的名字，
拼到一起必然撞名。所以汇集后的页名统一是 ``<成员序号3位>_<原页名>``：

- ``natural_sort_key`` 下 ``001_* < 002_*``（成员顺序被保住），
  同一成员内部 ``001_2 < 001_10``（页序被保住）；
- 拼版那种"版面 + 源图"的情形，两者用同一个前缀 ⇒ 版面的 ``001_1.jpg``
  与 ``stages/imposition/001_1.png`` 共享 stem，按页名天然对齐。

## 边界

- **只做一次、幂等**：重复调只会覆盖同名文件、补齐缺的，不会删用户的图；
  ``NNN_`` 前缀的**陈旧**文件（成员变了/页少了）会被清掉，其余不动。
- 成员缺这一步的产物/输入 ⇒ 记一条 note 跳过（不抛异常：聚合是"尽力而为"，
  一个成员没跑完不该让整次汇集失败），调用方把 note 展示给用户。

### 模块常量

| 名称 | 值 |
| --- | --- |
| MEMBER_PREFIX_WIDTH | `3` |
| AGGREGATE_PENDING_MARKER | `".aggregate-pending"` |

### `class IngestCopy`

一次复制：``source`` → ``target``。

### `class IngestPlan`

汇集计划（纯数据，可断言；:func:`run_ingest` 负责落盘）。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `total_files() -> int` | — |

### `class IngestResult`

汇集结果（给调用方做提示/日志）。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `set_pending_marker(task_dir, on: bool) -> None` | 写/删「正在汇集」标记（**永不抛**：它只是协作信号）。 |
| `is_pending(task_dir) -> bool` | 这个任务的成员产物是不是**还在汇集**。 |
| `member_prefix(index: int) -> str` | 成员序号（1 起）→ 三段零填充前缀（``1 -> "001"``）。 |
| `aggregate_page_name(index: int, name: str) -> str` | 成员页名 → 聚合任务里的页名（``1.jpg`` -> ``001_1.jpg``）。 |
| `is_generated_name(name: str) -> bool` | 这个名字是不是汇集器生成的（只看 ``NNN_`` 前缀）。 |
| `plan_ingest(store, task_id: str) -> IngestPlan \| None` | 算出「怎么把成员产物拼进聚合任务」；不是聚合任务/数据不全返回 ``None``。 |
| `run_ingest(store, task_id: str, progress=None) -> IngestResult` | 执行汇集（文件复制 + 派生数据 + 起点置为已完成）。 |

#### `plan_ingest(store, task_id: str) -> IngestPlan | None`

算出「怎么把成员产物拼进聚合任务」；不是聚合任务/数据不全返回 ``None``。

纯读：不建目录、不写文件（可以放心在界面线程调来预览页数）。

#### `run_ingest(store, task_id: str, progress=None) -> IngestResult`

执行汇集（文件复制 + 派生数据 + 起点置为已完成）。

``progress(done, total)`` 可选：每复制一个文件调一次（后台 worker 用它
报进度；每 20 个报一次，避免信号风暴）。

不是聚合任务 / 计划为空 ⇒ ``ValueError``（调用方不该静默成功）。

---

## `desktop.services.background_tasks`

源码：[`desktop/services/background_tasks.py`](../../desktop/services/background_tasks.py)

后台任务串行队列：同一时刻只做一件，按优先级一件一件来。

为什么要它（用户 2026-11-29）
=============================

启动后有三件"不急但吃资源"的活：

===================  ==========================================  ==========
任务                 实际开销                                    入口
===================  ==========================================  ==========
详情页预热           导入 400~700ms（后台线程）+ 构造 300ms      ``app.py``
                     （主线程，挑空闲档口）                      + 列表页导入
YOLO 模型预热        torch 导入 + 载权重（常驻服务子进程，吃核）   ``app.py``
字体扫描             ``fc-list`` 0.2s / fontTools 11~15s（子进程） 详情页构造
===================  ==========================================  ==========

原先三件活**各自**用自己的 ``QTimer`` / 线程排队，于是完全可能在同一个时刻
一起开跑：torch 正在载权重、字体扫描同时在啃 2965 个文件的 cmap、详情页又
在主线程上装配控件——CPU、磁盘、GIL 一起被抢。用户的口径很明确：**后台活也
要有个队列，一件一件来**。

顺序（用户指定的优先级）
========================

1. :data:`PRIORITY_DETAIL_PREWARM` —— 用户还在列表页时就把详情页备好；
2. :data:`PRIORITY_YOLO_PREWARM` —— 点「执行」之前把模型热好；
3. :data:`PRIORITY_FONT_SCAN` —— 只是补字体下拉列表，最不着急。

排队规则
========

1. **同一时刻只跑一件**：上一件 ``is_done()`` 为真才启动下一件。
2. **优先级小的先跑**；同优先级按登记先后。高优先级的活还在等自己的前置
   条件（典型是 YOLO 要等前台连续 30 秒无输入）时，**后面的活不许插队** ——
   这就是"有先后"。
3. **但也不许饿死**：前一件等条件超过 :data:`_STARVE_LIMIT_S` 还不动，就让
   下一件先跑（YOLO 那个 30 秒门槛在用户一直操作时永远不会满足，字体扫描
   不能因此一辈子轮不上）。任何时刻仍然**只有一件在跑**。
4. **超时放行**：一件活起来后卡住（主线程迟迟等不到空闲、子进程僵死）超过
   ``timeout_s``，记一笔日志、让下一件先走 —— 绝不把队列永久堵死。注意
   放行只是"不再等它"，已经起来的活没法撤回（线程/子进程无法凭空消失），
   所以每件的超时值都按"正常应该早就结束了"来定。

实现口径
========

- 全部方法都在**主线程**调用；:meth:`BackgroundTaskQueue.submit` 只登记
  ``(key, priority, start, is_done, is_ready)`` 四个可选回调，不阻塞；
- ``start()`` 必须**立刻返回**（起线程 / 起 QProcess），耗时要靠
  ``is_done()`` 轮询 —— 队列本身只做毫秒级判定，绝不自己干重活；
- 轮询节拍分两档：有活在跑 120ms（尽快发现跑完），只剩等条件的活 500ms
  （少唤醒一次 CPU 无所谓，反正没东西可跑）；
- 队列空了就**停表**，程序静置时零唤醒。

### 模块常量

| 名称 | 值 |
| --- | --- |
| PRIORITY_DETAIL_PREWARM | `10` |
| PRIORITY_YOLO_PREWARM | `20` |
| PRIORITY_YOLO_PROBE | `30` |
| PRIORITY_FONT_SCAN | `40` |
| _BUSY_TICK_MS | `120` |
| _WAITING_TICK_MS | `500` |
| _STARVE_LIMIT_S | `60.0` |
| _DEBUG_ENV | `"GUJI_TASK_QUEUE_DEBUG"` |
| _QUEUE | `None` |

### `class BackgroundTaskQueue(QObject)`

单线程（主线程）驱动的串行任务队列，见模块文档。

信号是给排障与自测用的：``job_started``/``job_finished`` 各带一个 key，
界面**不需要**连它们（后台活不该让用户看见进度条）。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(parent=None) -> None` | — |
| `submit(key: str, label: str, priority: int, start: Callable[[], None], is_done: Callable[[], bool], *, is_ready: Callable[[], bool] \| None=None, timeout_s: float=60.0) -> bool` | 登记一件活（幂等：同 key 已在队里就不再重复登记）。 |
| `cancel(key: str) -> bool` | 撤掉一件**还没开始**的活（正在跑的不撤：撤不掉，只能等它）。 |
| `is_running(key: str \| None=None) -> bool` | 正在跑的是不是 ``key``（不传 = 有没有活在跑）。 |
| `is_pending(key: str) -> bool` | ``key`` 还在队里（等条件或正在跑），即"还没轮到/还没跑完"。 |
| `snapshot() -> list[dict]` | 当前排队/运行状态（排障与自测用，按将要执行的顺序）。 |
| `shutdown() -> None` | 退出前停表清队（**不**负责停线程/子进程，那些由各自的模块收尾）。 |

##### `submit(key: str, label: str, priority: int, start: Callable[[], None], is_done: Callable[[], bool], *, is_ready: Callable[[], bool] | None=None, timeout_s: float=60.0) -> bool`

登记一件活（幂等：同 key 已在队里就不再重复登记）。

:return: True=本次真的入队；False=已被去重（对方更急的优先级会合并）。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `queue() -> BackgroundTaskQueue` | 进程内唯一的队列（首次调用时创建 —— 需要已有 QApplication）。 |
| `submit(key: str, label: str, priority: int, start: Callable[[], None], is_done: Callable[[], bool], *, is_ready: Callable[[], bool] \| None=None, timeout_s: float=60.0) -> bool` | 把一件后台活登记进队列（**没有 Qt 环境时同步跑**，保证 CLI 里照常工作）。 |
| `shutdown() -> None` | 退出前停表（幂等；不负责停线程/子进程）。 |
| `is_pending(key: str) -> bool` | 这件活还在队里吗（等条件 / 正在跑）。没建过队列 ⇒ False。 |

#### `submit(key: str, label: str, priority: int, start: Callable[[], None], is_done: Callable[[], bool], *, is_ready: Callable[[], bool] | None=None, timeout_s: float=60.0) -> bool`

把一件后台活登记进队列（**没有 Qt 环境时同步跑**，保证 CLI 里照常工作）。

调用方只需保证 ``start`` 立刻返回、``is_done`` 廉价 —— 其余交给队列。

---

## `desktop.services.detect_export`

源码：[`desktop/services/detect_export.py`](../../desktop/services/detect_export.py)

把「每页的框」画回原图并落盘（**纯函数模块，无 Qt**）。

这一块原本只存在于 CLI 那条路上（``functions.detect`` 的 ``--save``），
独立「检测版框」模块页要导出同样的标注图时，若在页面里再写一遍，就会
出现两套「按槽位取名/配色」的代码——那正是 :mod:`utils.box_draw` 当初被
抽出来的原因（配色与命名必须处处一致）。所以规则本体在
:func:`utils.box_draw.draw_slots`，本模块只做**遍历 + 落盘**。

⚠️ **重依赖的导入时机**：本模块在**worker 线程**里被 :class:`CallableJob`
调用（见 ``desktop/modules/detect/page.py``），而画框/读写图都要 ``cv2``。
GUI 主进程**绝不能**在这里 import 到 cv2（实测 ``import functions.detect``
会把 cv2 拖进启动路径）——所以 cv2 相关导入全部放进函数内部，让它发生
在子线程里。这也是本模块不 import 任何 Qt 的原因：它必须能被线程安全调用。

输出命名沿用 detect 的口径：``<原文件名去后缀>.png``（全分辨率无损位图，
适合线框标注）。用 ``.png`` 而不是原图的后缀，是因为标注图是**中间核对
产物**，不该让人误以为能替换原图。

**YOLO 数据集切片**（:func:`export_yolo`，用户 2026-10-16）是同一批框的另一种
交付形态：按页序把原图复制成 ``<名称>-1.jpg``、标签写成同名的
``<名称>-1.txt``，一起放进 ``<导出目录>/<名称>/{images,labels}/``（名称同时
是父节点目录名与文件名前缀，默认取任务名/源名）。没有框的页写**空文件**
（负样本）。两类别的映射见 ``utils.box_geometry`` 的 ``YOLO_CLASS_NAMES``
（左框/右框都算 0 号 harfcontent，整幅是 1 号 fullcontent）——那是唯一一份
类别顺序，本模块不重抄。

### 模块常量

| 名称 | 值 |
| --- | --- |
| EXPORT_SUFFIX | `".png"` |
| YOLO_IMAGES_DIRNAME | `"images"` |
| YOLO_LABELS_DIRNAME | `"labels"` |
| YOLO_LABEL_SUFFIX | `".txt"` |
| SLICE_META_NAME | `"data.json"` |

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `yolo_dataset_dir(dest, name: str) -> Path` | ``(导出的父目录, 名称)`` → 这一次导出的数据集切片目录。 |
| `yolo_entries(images: Sequence, boxes: Mapping[str, Sequence]) -> list` | ``(图片清单, {页名去后缀: 槽位})`` → :func:`export_yolo` 的入参。 |
| `yolo_label_lines(slots, image_size) -> Optional[list]` | 槽位 + 原图尺寸 → YOLO 标签行；**尺寸未知且有框**时返回 ``None``。 |
| `export_yolo(entries: Iterable[tuple], dest: Path \| str, name: str, task_id: str='', source: str='', report: Optional[Callable[[str], None]]=None, progress: Optional[Callable[[int, int], None]]=None) -> dict` | 把一批 ``(图片路径, 槽位)`` 导出成 YOLO 数据集的**一整块切片**。 |
| `annotated_name(source: Path \| str) -> str` | 原图路径 → 标注图**文件名**（``<stem>.png``）。 |
| `export_annotated(entries: Iterable[tuple], dest: Path \| str, report: Optional[Callable[[str], None]]=None, progress: Optional[Callable[[int, int], None]]=None, single_column: bool=False) -> list` | 把一批 ``(图片路径, 槽位)`` 画框后写到 ``dest``。 |
| `entries_from_mapping(images: Sequence, boxes: Mapping[str, Sequence]) -> list` | ``(图片清单, {页名去后缀: 槽位})`` → :func:`export_annotated` 的入参。 |

#### `yolo_dataset_dir(dest, name: str) -> Path`

``(导出的父目录, 名称)`` → 这一次导出的数据集切片目录。

用户 2026-10-16 定的形状（「就是要有个父节点名称」）::

    <dest>/<name>/
        images/<name>-1.jpg     # 原图按页序复制（保留原后缀）
        labels/<name>-1.txt     # 同名标签；没有框的页是空文件（负样本）

名称同时是**父节点目录名**与**文件名前缀**（一个字段，见设置页与弹窗）。
按 :func:`desktop.utils.files.safe_dirname` 洗掉非法字符——它要当目录名
也要当文件名前缀。

#### `yolo_entries(images: Sequence, boxes: Mapping[str, Sequence]) -> list`

``(图片清单, {页名去后缀: 槽位})`` → :func:`export_yolo` 的入参。

⚠️ 与 :func:`entries_from_mapping` 的**唯一区别**：这里**一张不落**。
没有框的页也要出一份**空标签**当负样本（用户 2026-10-16：「写空标签当
负样本」）——按"只取有框的页"过滤会把整批的背景页全丢掉，训练出来的模型
只见过"有内容"的页面。

#### `yolo_label_lines(slots, image_size) -> Optional[list]`

槽位 + 原图尺寸 → YOLO 标签行；**尺寸未知且有框**时返回 ``None``。

行格式（YOLO detection 的标准形）::

    <类别号> <cx> <cy> <w> <h>      # 四个数都按图宽/图高归一化到 0~1

- 无框 → 空表（调用方照样写文件，那就是负样本）；
- 有框、尺寸读不出来（图被删/损坏）→ ``None``：归一化没有基准，只能跳过
  这一页（写空标签等于把"有框的页"谎报成负样本，比跳过更糟）；
- 类别号取自 ``utils.box_geometry`` 的类别顺序（**左框/右框都算半幅**，
  整幅才是 1 号），本函数不另写数字。

#### `export_yolo(entries: Iterable[tuple], dest: Path | str, name: str, task_id: str='', source: str='', report: Optional[Callable[[str], None]]=None, progress: Optional[Callable[[int, int], None]]=None) -> dict`

把一批 ``(图片路径, 槽位)`` 导出成 YOLO 数据集的**一整块切片**。

参数：

- ``entries``：``[(图片路径, 槽位), …]``，**应含无框的页**（见
  :func:`yolo_entries`）——列表顺序即导出编号顺序（``<名称>-1``、
  ``<名称>-2``…），调用方按页序给；
- ``dest``：用户在弹窗里选的**导出目录**（这批切片放它下面）；
- ``name``：父节点名 = 文件名前缀（弹窗里的「名称」字段）；
- ``task_id`` / ``source``：来龙去脉，写进切片的 ``data.json``（见
  :data:`SLICE_META_NAME`）。任务流程那条链有任务号，独立页那条链只有源名
  （可以是空串，字段照写）；
- ``report`` / ``progress``：同 :func:`export_annotated`。

落点（见 :func:`yolo_dataset_dir`）::

    <dest>/<name>/images/<name>-1.jpg     # 原图复制（保留原后缀）
    <dest>/<name>/labels/<name>-1.txt     # 同名标签；无框 → 空文件（负样本）
    <dest>/<name>/data.json               # 本次导出的凭据（任务号/类别顺序/统计）

返回统计（供界面写状态行）::

    {"folder": Path, "images": [路径, …], "labels": [路径, …],
     "labeled": 有框页数, "empty": 空标签页数, "skipped": [页名, …],
     "boxes": 写进去的框总数}

⚠️ **图片是复制过去的**（用户 2026-10-16 改定，推翻此前"只写标签"）：
源图随时可能被删/被移走，而训练集必须自包含——图片与标签同名同号地放在
同一块切片里，直接把它拷进数据集根目录就能训。

⚠️ 单页失败（源图被删、读不出尺寸、磁盘写不动）**只跳过这一页**，不中断
整批：编号仍按它在清单里的位置算，不重排（重排会让"第 7 页"变成别的页，
对不上原始来源）。

#### `export_annotated(entries: Iterable[tuple], dest: Path | str, report: Optional[Callable[[str], None]]=None, progress: Optional[Callable[[int, int], None]]=None, single_column: bool=False) -> list`

把一批 ``(图片路径, 槽位)`` 画框后写到 ``dest``。

参数：

- ``entries``：``[(图片路径, 槽位), …]``。``槽位`` 是
  :mod:`utils.box_geometry` 的槽位表示（半幅 2 槽 / 整幅 1 槽，缺失侧
  ``None``）；外观（名字与颜色）由 :func:`utils.box_draw.slot_names_colors`
  按**槽位**给，调用方不传也不该自己拼；
- ``dest``：输出目录，**已存在直接写**（覆盖由调用方与用户确认过，见
  模块页的「目录已存在，是否覆盖」）；
- ``report``：人读日志回调（``Callable[[str], None]``），每页调一次；
- ``progress``：结构化进度回调（``Callable[[done, total], None]``），
  每处理完一页调一次（**含读不出来/画框失败的那页**——它也被走过了）。
  与 ``report`` 分开是因为两者用途不同、频率与内容也不同（一个给人看、
  一个驱动进度条）；``progress`` 是可选的，CLI 那条路不传。
- ``single_column``：整本书已判定为**单栏书**（``utils.book_layout``）时
  为真——横跨整页的半幅框标「半幅」而不是「左框/右框」，与界面上看到的
  标注一致。CLI 那条路拿不到全书统计，保持默认 False（旧行为）。

返回：写出的文件路径列表（成功的那几张）。

⚠️ **一页框都没有也照样写**（就是一张没画的原图）：用户导出的是"这批
页面图 + 我认定的框"，漏掉没框的页会让他以为程序跳过了它。
单页失败（文件被删、图片损坏、磁盘满）不中断整批——记进返回值之外的
日志，由调用方决定要不要提示；只有 ``cv2``/``numpy`` 装不上这种
整批性的问题才会抛出去。

#### `entries_from_mapping(images: Sequence, boxes: Mapping[str, Sequence]) -> list`

``(图片清单, {页名去后缀: 槽位})`` → :func:`export_annotated` 的入参。

⚠️ **只取** ``boxes`` 里有的页：没有框的页不导出，用户要的是"我标了框
的那些页"。（若产品口径要"整批都导出"，改这里一处即可，别改导出循环。）

---

## `desktop.services.font_catalog`

源码：[`desktop/services/font_catalog.py`](../../desktop/services/font_catalog.py)

第四步的字体候选目录：已知候选 + 后台扫一次的系统字体。

为什么要这个模块
----------------
`utils.fonts.selectable_entries()` 是一张**静态候选表**，查它只花几毫秒，
足以覆盖日常字体。但用户自己装的补字字体（花园明朝、BabelStone Han…）只有
真扫描才能发现，而它们恰恰是古籍异体字最需要的。

扫描的代价取决于系统给不给索引：有 fontconfig 时（Linux 常态）
``fc-list :charset=…`` 一次缓存查询 **0.2 秒**就完事，一个字体文件都不读；
没有索引（Windows/macOS）才退回 fontTools 逐文件读 cmap（本机 2965 个字体
11~15 秒），而 fontTools 是**纯 Python**——放进 GUI 进程的线程里会一路抢 GIL，
所有绘制/布局都被拖慢一倍以上（实测同一段控件建+绘制 24ms → 52ms，用户日志里
甚至出现 5.3 秒无响应）。所以无论哪条路，规矩都一样：

1. **扫描跑在独立子进程**（`_ScanProcess` → ``python -m utils.font_scan``）：
   GUI 进程零 GIL 竞争，界面完全不受影响；子进程自己把 nice 调低，尽量让路；
2. **命中磁盘缓存就一个字体文件都不读**（缓存放在用户级 cache 目录，不是
   /tmp——tmpfs 每次重启清空，等于每次开机都重扫，那正是"第一次启动卡、
   第二次就好"的根因）；
3. **全局只启动一次**，**启动时机交给后台串行队列**（
   ``desktop.services.background_tasks``，排在三件后台活的最后：详情页预热 →
   YOLO 预热 → 字体扫描），且**绝不挡住出 PDF 的路**：生成 PDF 只用
   `utils.fonts` 的静态候选表，本模块纯粹服务于"给用户看的字体列表"。

用户在前三步干活的那点空闲，足够后台把列表补全；直接进第四步也能用，
只是列表是静态候选（扫描完成后会自动补进来）。

### 模块常量

| 名称 | 值 |
| --- | --- |
| AUTO_LABEL | `"自动（仿宋优先）"` |
| AUTO_VALUE | `""` |
| FONT_SCAN_TIMEOUT_S | `120.0` |
| _CATALOG | `None` |

### `class FontCatalog(QObject)`

字体候选目录（进程内单例，见 `catalog()`）。

- ``choices()``：立刻给出可用列表（静态候选 + 已扫到的），**不阻塞**；
- ``start_scan()``：缓存命中直接补进列表，否则后台子进程扫一次，完成后发
  ``scan_finished``。重复调用直接返回。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(parent=None)` | — |
| `choices() -> list[tuple[str, str]]` | 下拉候选 ``(中文显示, 参数值)``：自动 + 已知 + 扫描到的。 |
| `is_scanning() -> bool` | 后台扫描是否在跑（界面可据此显示"扫描中"）。 |
| `is_started() -> bool` | 本会话是否已经请求过扫描（``start_scan`` 只干一次活）。 |
| `start_scan() -> None` | 补齐字体列表；**只启动一次**，且缓存命中时不起任何进程。 |
| `stop_scan() -> None` | **只发中止请求**，不等待：给信号处理函数用（那里不能阻塞）。 |
| `shutdown(timeout_ms: int=1000) -> None` | 退出前收尾扫描子进程：先请它收手，等不到才强杀。 |

##### `choices() -> list[tuple[str, str]]`

下拉候选 ``(中文显示, 参数值)``：自动 + 已知 + 扫描到的。

⚠️ 按**显示名**去重：扫描结果里常出现与已知候选同名的字体（都叫
"楷体"），留两个同名项对用户没有意义，还容易选错。

##### `is_started() -> bool`

本会话是否已经请求过扫描（``start_scan`` 只干一次活）。

True ⇒ 列表要么已经就绪、要么正在后台跑，**不必再排一次队**
（``start_background_scan`` 被多处调用时避免登记空转的活）。

##### `start_scan() -> None`

补齐字体列表；**只启动一次**，且缓存命中时不起任何进程。

调用时机无所谓（进第四步、回到第一步、启动预构造详情页都行）：
命中缓存是几毫秒的 JSON 读，未命中才起低优先级子进程，主线程始终不被拖住。

##### `shutdown(timeout_ms: int=1000) -> None`

退出前收尾扫描子进程：先请它收手，等不到才强杀。

⚠️ 为什么必须有这一步：扫描要跑十几秒，用户随时可能在它跑着时退出。
``terminate()`` 会让子进程在下一个字体文件前停在 ``fontTools`` 里
（SIGTERM），``kill()`` 是最后手段——反正马上就退，比留着野进程干净。
⚠️ 换进程后这里**不再有** "QThread: Destroyed while thread is still
running" 的 SIGABRT 风险（2026-11-28 的 hupper 退出码 -6 就是这个），
但野进程仍要收：只管子进程句柄。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `catalog() -> FontCatalog` | 进程内唯一的字体目录（首次调用时创建，需要已有 QApplication）。 |
| `start_background_scan() -> None` | 补齐系统字体列表：**登记到后台队列，排最后**（缓存命中则零成本）。 |
| `stop_background_scan() -> None` | 请求中止后台扫描（**不阻塞**，信号处理函数里可调）。 |
| `shutdown_background_scan(timeout_ms: int=1000) -> None` | 退出前等后台扫描收手；没建过目录就直接返回（不无中生有）。 |

#### `start_background_scan() -> None`

补齐系统字体列表：**登记到后台队列，排最后**（缓存命中则零成本）。

⚠️ 为什么不直接起子进程（用户 2026-11-29）：启动后同时有几件后台活
（详情页预热 / YOLO 载模型 / 字体扫描），各起各的会撞在一起抢 CPU 与磁盘。
统一走 ``desktop.services.background_tasks`` 的串行队列：详情页预热 →
YOLO 预热 → 字体扫描，同一时刻只跑一件。

字体列表只有第四步「设置」用到，**谁都不急**，所以排最后；缓存命中时
``start_scan`` 只是读一次 JSON 并排一拍信号，"启动即完成"，不占队列带宽。

---

## `desktop.services.imposition.auto`

源码：[`desktop/services/imposition/auto.py`](../../desktop/services/imposition/auto.py)

自动拼版：按提交计划/文件名把源图两两配成页。

从 ``desktop/services/imposition.py`` 拆出（2026-11-22）。配对规则
（左侧别 + 页号连续 + 整幅单独成页）的唯一实现在 ``auto_impose_pages``。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `expand_role_aliases(roles: dict[str, str]) -> dict[str, str]` | 角色表补上**同一页的各种文件名写法**（按页号归并）。 |
| `source_kind(path, role_for=None) -> str` | 源图形态：优先用提交计划的 ``role``，缺失时回落到文件名后缀。 |
| `auto_impose_pages(files: list, role_for=None, ignore_sides: bool=False) -> list[dict]` | 自动拼版（用户 2026-09-30 规则，**唯一实现**）： |

#### `expand_role_aliases(roles: dict[str, str]) -> dict[str, str]`

角色表补上**同一页的各种文件名写法**（按页号归并）。

背景（用户 2026-10-23，任务 0004）：提交计划按**产物 label** 记录身份，
而拼版拿到的是下游产物文件名。正常链路名字一路不变（detect 提交 →
去底色到拼版都沿用 stem），但跨版本/人工改侧别会让两边的写法不一致：

- 计划已归一化成无后缀 ``1100``，旧产物还叫 ``1100-l.png``；
- 用户把某页指定成左半幅后计划叫 ``1100-l``，旧产物还叫 ``1100.png``。

⚠️ 归并规则：**该页只有一个 role** 时，``<页号>`` / ``-l`` / ``-r`` /
``_l`` / ``_r`` 全部认这个 role；该页有**多个** role（真双栏页的左右两张）
时**不造别名**，只认精确 label——否则会把左右两张都认成同一边。

⚠️ 已存在的精确 label 永远优先，不会被别名覆盖。

#### `source_kind(path, role_for=None) -> str`

源图形态：优先用提交计划的 ``role``，缺失时回落到文件名后缀。

判定顺序（**唯一口径**，用户 2026-10-23 确认）：

1. **提交计划**（``boxes.json`` 的 ``plan.outputs``，按产物 label 一一对应）
   ——``role`` 直接给出 ``full / half-left / half-right / half-unsided``；
   旧产物名 ``<页号>-l/-r`` 也能通过别名认到该页的无后缀角色；
2. **文件名后缀** ``-l`` / ``-r``（该图在计划里查不到时才用）；
3. 都没有 → **整幅**（单独一页，不与任何图配对）。

⚠️ 第 1 层的前提是**流程里能沿连线找到喂给拼版的检测节点**（不是随便找
一份 ``boxes.json``）；找不到（无检测步骤 / 旧任务没有计划 / 独立拼图页
没有任务存储）就整体降级到 2~3——即"整批输入都按文件名判"，**不做**
整本书形态推断：没有逐页证据时，猜出来的单栏/双栏只会把图错配。

``role_for`` 是 ``(路径文本) -> role | None``：任务详情页从
``boxes.json`` 的提交计划建映射（见 ``expand_role_aliases``）。

#### `auto_impose_pages(files: list, role_for=None, ignore_sides: bool=False) -> list[dict]`

自动拼版（用户 2026-09-30 规则，**唯一实现**）：

1. **默认两张半栏拼一页**：配对必须是「前一个左半幅 + 当前右半幅」
   （序号在前的进右槽，与手动配对口径一致）。例：``3-r, 3-l, 4-r,
   4-l, 5-r`` 从 ``3-l`` 起 → ``(3-l, 4-r)、(4-l, 5-r)``；从 ``3-r``
   起 → ``[3-r]、(3-l, 4-r)、(4-l, 5-r)``（首位右半幅前面没有左半幅，
   单独一页）；
2. **页号必须连续**：不连续的图片不可以合并在一页——``3-l`` 之后隔着
   已用掉的 4 直接来 ``5-r``，则 ``3-l`` 单独一页、``5-r`` 重新开始；
   文件名无数字前缀的图永不配对；
3. **整幅(fullcontent)标注的图单独一页**，不与任何图配对；等配对的
   上一张因此落单、也单独一页；整幅之后拼版重新开始；末尾落单的
   左半幅同样单独一页。
4. **无侧半幅（``half-unsided``）同样可以两两配对**（用户 2026-10-23）：
   单栏书 / 窄页的产物名没有 ``-l``/``-r``，但提交计划把它记成半幅。
   两张连续的 ``half-unsided`` 拼一页，序号在前的同样进右槽；它**不与**
   带侧别的半幅混拼（``role_for`` 缺失时按文件名，即退回旧行为）。

``role_for``：``(路径文本) -> role | None``，任务详情页用它把
``boxes.json`` 提交计划里的角色喂进来；``None`` = 只看文件名后缀。

``ignore_sides``（用户 2026-12-21，「忽略图片左右相关性」二级选项）：
勾上后**完全无视**文件名侧别标记、页号连续性与提交计划角色，从起始
那张起按**列表顺序**两两硬配——第 1 张进右槽、第 2 张进左槽，依次
下去（``make_page`` 的口径：序号在前的进右槽），末尾落单的一张单独
一页。整幅图也参与配对（用户确认：该模式下不再单独成页）。尺寸读
不到的图跳过，不占配对位次。默认 ``False`` = 走上面的规则，行为不变。
遍历按源清单顺序（``natural_sort_key``：同页号 r 在前），产出的
页清单顺序即 PDF 页序。尺寸读不到的图跳过（不产出残页）。

---

## `desktop.services.imposition.compose`

源码：[`desktop/services/imposition/compose.py`](../../desktop/services/imposition/compose.py)

拼版合成：把版面页摆到底色上、紧裁落盘（PIL，无 Qt）。

从 ``desktop/services/imposition.py`` 拆出（2026-11-22）：``compose_page``
管单页、``compose_doc`` 管整轮（持锁 + 清扫）。

### 模块常量

| 名称 | 值 |
| --- | --- |
| _COMPOSE_MAX_WORKERS | `4` |

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `source_stamp(path) -> tuple[str, int, int] \| None` | 源图的**新鲜度签名**（路径 + mtime_ns + 字节数）；读不到返回 None。 |
| `is_binary_source(image, path) -> bool` | 二值稿判据的**带缓存**版本（``image`` 是已经解码好的那张，省一次解码）。 |
| `page_bounds(page: dict) -> tuple[float, float, float, float]` | 一页的**内容范围**：所有图外接框的并集（用户说的「图片的四个区域」）。 |
| `compose_page(page: dict, background=TRANSPARENT_BACKGROUND)` | 一页拼版 → PIL **RGBA** 图：所有图外接框的紧裁。 |
| `flatten_onto_background(source, target, background=WHITE_BACKGROUND) -> None` | 把一张图片（可能带透明）压到指定底色上，原子写出 PNG 到 ``target``。 |
| `compose_doc(doc: dict, dest_dir, report=None, background=TRANSPARENT_BACKGROUND, suffix_for=None, only=None, should_stop=None, on_written=None) -> list[Path]` | 把拼版文档落成 ``dest_dir/0001.png`` …（列表顺序即页序）。 |

#### `page_bounds(page: dict) -> tuple[float, float, float, float]`

一页的**内容范围**：所有图外接框的并集（用户说的「图片的四个区域」）。

没有纸张概念之后，产出图就是这块范围的紧裁——所以用户把图挪远/拉大，
产出就跟着变大，不会被裁掉。

#### `compose_page(page: dict, background=TRANSPARENT_BACKGROUND)`

一页拼版 → PIL **RGBA** 图：所有图外接框的紧裁。

⚠️ 旋转方向必须与画布一致：``rotation`` 按 **Qt 顺时针**口径存，
PIL ``rotate`` 是**逆时针**，所以这里取负。两边口径写反的话，画布上
转 90°、落盘却反向 90°，用户会看到"生成的 PDF 和图里不一样"。

⚠️ **底默认是透明的，不铺白**（用户 2026-10-10：白底烙进成品页图后，编辑器
里统一变换/裁剪全带着白底走，去底图白拼了）。消费方各自处理 alpha：
PDF 侧 ``functions/print._load_image`` 压平到白纸；编辑器/预览按 RGBA
显示。⚠️ 返回 **RGBA**，调用方别再 ``convert("RGB")``（透明处会变黑）。
要**不透明**成品（独立拼图页「导出成品」，2026-10-13 用户）就显式传
:data:`WHITE_BACKGROUND`——任务流程的默认值不变。

⚠️ 只做**真正需要的步骤**（用户 2026-12-03「一次只执行该执行的步骤」）：
尺寸没变就不做 LANCZOS 缩放、角度为 0 就不旋转、没发生几何变换就不做
二值阈值化（源图 alpha 本来就只有 0/255），没有透明通道的源图不裁透明边、
也不走 alpha 合成（直接 ``paste``）。输出与逐步全做**逐像素一致**。

⚠️ 去底色源图（P + tRNS 的纯黑二值墨）走**单通道墨蒙版**快速路径
（:func:`_compose_alpha_canvas`，2026-12-16 提速）：透明底/白底都与旧 RGBA
路径逐像素一致，只是不再让 4 通道整幅缩放/旋转/合成。

参数:
    page: 版面页字典（``normalize_page`` 过的口径）。
    background: 画布底色 RGBA 四元组；透明底 :data:`TRANSPARENT_BACKGROUND`
        （默认，低层兼容）或白底 :data:`WHITE_BACKGROUND`（任务流程/独立
        导出成品现在都用它，2026-12-16 用户：写盘白底）。

#### `flatten_onto_background(source, target, background=WHITE_BACKGROUND) -> None`

把一张图片（可能带透明）压到指定底色上，原子写出 PNG 到 ``target``。

用途：独立拼图页「导出成品」时，**手工修饰过的整页组合**（存在
``singletask/拼图/edited/`` 的手改缓存，编辑器写出的是 RGBA）不走
``compose_page`` 重新合成、而是整张盖回成品——那张图也要与导出口径
同底色，否则手改页透明、合成页白底，一批成品两种底。

参数:
    source: 源图片路径（任意 PIL 可读格式）。
    target: 输出 PNG 路径（原子写，见 :func:`_save_page_atomic`）。
    background: 底色 RGBA 四元组，与 :func:`compose_page` 同一口径。

#### `compose_doc(doc: dict, dest_dir, report=None, background=TRANSPARENT_BACKGROUND, suffix_for=None, only=None, should_stop=None, on_written=None) -> list[Path]`

把拼版文档落成 ``dest_dir/0001.png`` …（列表顺序即页序）。

``suffix_for``：可选 ``(page) -> ".png" | ".jpg"``——**成品后缀随该页源图走**
（用户 2026-10-17：「输入是 png 就输出 png，输入是 jpg 就输出 jpg」），任务
流程传 :func:`page_product_suffix`；**不传则一律 ``.png``**（独立拼图页
「导出成品」的既有口径：白底 PNG 就是交付物）。

``should_stop``（可选）：``() -> bool``；每页开始前问一次，True 就**停手**
（仍会做收尾清扫）。要解决的是关窗/退出：拼版合成一页要 ~0.5s，不能中断的话
``QThread.wait()`` 必然超时、线程被摘出后带着进程一起被析构 → Qt abort
（2026-12-03 用户报「拼版时程序崩了」的那份日志里的
``QThread: Destroyed while thread is still running``）。已写出的页都是原子写，
下一轮按签名会自愈，所以中途停手不留坏数据。

``only``（可选）：**只重合成这几页**（0 基页序下标集合，**迭代顺序即写入顺序**）。
用户 2026-10-18：「不是所有图片都重新存储一份，只存储当前拼版的图片页」——一页
合成要开两张原图 + 缩放 + 旋转 + alpha + 编码，整本 85 页叠起来就是好几秒，而
用户刚拖的往往只是其中一页。给 ``None``（默认）= 按文档顺序全量，语义与改造前
**逐字节一致**。
⚠️ 只写给定的页，**清扫照做**（多出来的页号/别的后缀仍要删）——删页/换格式
这类操作若只写一页却不清理，第四步会把残留的旧页也打进 PDF。
⚠️ 顺序有意义：调用方把"用户正看着的那一页"排在前面，全量那一轮也能**先**把
他改的那页写出来（不必等整本跑完）。

返回写出的文件列表（顺序与页序一致）。**多余的旧文件会被清掉**——否则
用户删掉一页后，上一轮多出来的 ``0007.png`` 还会被第四步当成一页打进 PDF。
只清理本函数自己命名形态的文件（``\d{4}.png`` / ``\d{4}.jpg``），
不碰目录里的别的东西。

单页合成失败时跳过该页（不写文件），其余页照常。任务目录不存在时
（任务被删）直接返回空列表。

⚠️ 整轮**持 :data:`_COMPOSE_LOCK`**：后台防抖合成与点「生成PDF」前的同步合成
会打到同一个目录，不串行化就会出现"一个线程在写、另一个在清"——详见该锁
的注释。

``report``：可选的进度回调 ``(done, total)``，每处理完一页调一次（**含
失败的那页**——它也被处理过了，只是不写文件）。独立拼图页靠它显示进度
（任务流程里后台防抖那条路不传，用户不需要看）。
⚠️ 回调在 :data:`_COMPOSE_LOCK` **内**调用，所以它只许发信号、不许做
可能重入本模块的事（例如再调一次 ``compose_doc`` 会死锁）。

``background``：成品页画布底色，语义与 :func:`compose_page` 一致——
默认透明底（低层兼容：PDF 侧压平白纸）；独立拼图页「导出成品」显式传
:data:`WHITE_BACKGROUND`，2026-12-16 起任务流程 `ImpositionComposeWorker`
也显式传白底（成品不再透明）。

``on_written``（可选）：``(index, page) -> None``，**每成功写出一页就调一次**。
任务流程拿它把该页的内容签名立刻记进侧车文件：整轮若被关程序/崩溃打断，
已写出的页下次不必重跑（2026-12-03 用户报「很早拼过的页这次又全部重算」）。
⚠️ 与 ``report`` 一样在 :data:`_COMPOSE_LOCK` 内调用：只许发信号/写小文件，
    不许重入本模块（再调 ``compose_doc`` 会死锁）。

⚠️ 多页时走**页级线程池**（:func:`_compose_worker_count`，最多
:data:`_COMPOSE_MAX_WORKERS` = 4 线程）：每页的合成 + PNG/JPEG 编码在工作
线程里并行完成（实测再快 2~2.6 倍），落盘、清扫、``report`` / ``on_written``
仍在调用线程按 ``order`` 顺序执行——进度单调递增、签名按页序记录，与串行
路径逐字节一致。``should_stop`` 在**提交每一页前**问一次；已经提交在飞的页
会写完再停（最多 workers 页）。单页或单核机器仍走原串行路径。

---

## `desktop.services.imposition.compose_proc`

源码：[`desktop/services/imposition/compose_proc.py`](../../desktop/services/imposition/compose_proc.py)

拼版合成的**子进程服务**（无 Qt；GUI 侧包装见
``desktop/workers/imposition_compose_host.py``）。

为什么有它（用户 2026-12-17）：

> 「拼版功能不要影响前端界面渲染，后端执行。」

合成此前已经放进后台线程（``ImpositionComposeWorker``），但 PIL 缩放/旋转/
编码期间**攥着 GIL**，整本合成的几分钟里 GUI 主线程抢不到 Python 执行权——
切步骤、建列表、重绘全在卡（"切换到 PDF排版页面不丝滑"的真因）。把它挪进
**独立子进程**（与阶段 worker / PDF 渲染服务同一思路），GIL 隔离才真的成立。

协议（stdin 一行一个请求、stdout 一行一个事件，JSON Lines / UTF-8）：

- 请求 ``{"id": n, "doc": {...}, "out_dir": "…", "only": [0,3] | null,
  "background": [r,g,b,a] | null, "suffix_source": true|false}``
- 事件 ``{"id": n, "event": "progress", "done": d, "total": t}``
       ``{"id": n, "event": "written", "index": i, "signature": "…"}`
       ``{"id": n, "event": "finished", "count": c}``
       ``{"id": n, "event": "failed", "message": "…"}``

GUI 侧一次只放一个请求（单飞由 ``imposition_layout.compose`` 维护），服务
**串行**处理。进程被 kill 也安全：成品逐页**原子落盘**（``write_bytes_atomic``），
已写页的 ``written`` 事件早已送达 GUI 并记进签名侧车，下次增量自愈。
启动方式：源码 ``python desktop.py --compose-worker``、打包 ``guji.exe
--compose-worker``（路由见 ``desktop/entry.py``）。GUI 把它当**常驻服务**：
进程活着就一直复用（省掉每轮 1~2s 的解释器/依赖导入），取消 = kill，下次
请求再惰性拉起。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `handle_request(request: dict, emit) -> None` | 执行一个合成请求并把事件流交给 ``emit``（纯函数，自测可直接调用）。 |
| `serve() -> int` | 子进程主循环：stdin 逐行收请求 → 合成 → stdout 逐行发事件。 |

#### `handle_request(request: dict, emit) -> None`

执行一个合成请求并把事件流交给 ``emit``（纯函数，自测可直接调用）。

``emit`` 收一个 dict（事件）。事件顺序：``written`` / ``progress`` 逐页
交错（与 ``compose_doc`` 的回调口径一致），最后恰一个 ``finished`` 或
``failed``。

---

## `desktop.services.imposition.constants`

源码：[`desktop/services/imposition/constants.py`](../../desktop/services/imposition/constants.py)

拼版的常量：槽位/落盘命名、底色、锁、源图形态键与角色映射。

从 ``desktop/services/imposition.py`` 拆出（2026-11-22）：只放常量，不做
任何计算。槽位/坐标/底色的口径说明见本包 ``__init__``。

### 模块常量

| 名称 | 值 |
| --- | --- |
| ITEMS_PER_PAGE | `2` |
| FILE_FMT | `"{:04d}.png"` |
| PNG_SUFFIX | `".png"` |
| JPG_SUFFIX | `".jpg"` |
| JPEG_QUALITY | `95` |
| _CN_DIGITS | `"零一二三四五六七八九"` |
| SOURCE_LEFT | `"left"` |
| SOURCE_RIGHT | `"right"` |
| SOURCE_FULL | `"full"` |
| SOURCE_HALF_UNSIDED | `"half-unsided"` |

---

## `desktop.services.imposition.document`

源码：[`desktop/services/imposition/document.py`](../../desktop/services/imposition/document.py)

拼版文档（页/项）的收敛、命名与页级查询。

从 ``desktop/services/imposition.py`` 拆出（2026-11-22）：只管文档结构与
页级纯查询，不碰像素。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `page_product_suffix(page: dict) -> str` | 一页成品的**输出后缀**：源图全是 jpg/jpeg ⇒ ``.jpg``，否则 ``.png``。 |
| `product_path(dest_dir: Path \| str, index: int, page: dict) -> Path` | 第 ``index``（0 基）页成品的落盘路径：``dest/0001.png`` / ``dest/0001.jpg``。 |
| `is_product_file(candidate: Path \| str) -> bool` | 这个文件是不是**拼版成品页**（``NNNN.png`` / ``NNNN.jpg``，4 位数字名）。 |
| `normalize_page(page) -> dict \| None` | 把任意来源的一页拼版收敛成合法形状；不可修复时返回 None。 |
| `normalize_doc(doc) -> dict` | 整份文档收敛：``{"enabled", "pages", "removed"}``（永不为 None）。 |
| `page_label(index: int) -> str` | 页序（0 起）→ 页码文案：``第1页`` / ``第12页`` / ``第100页``。 |
| `used_source_files(doc: dict) -> set[str]` | 已被任何一页拼版引用的源图（用于算「剩余未被选择拼版的图片」）。 |
| `remaining_files(files: list, doc: dict) -> list` | 源清单里**还没被任何拼版页用过、也没被删除**的图片（顺序沿用源清单）。 |
| `removed_source_files(doc: dict) -> set[str]` | 被用户「删除图片」移出选择范围的源图路径集合（软删除黑名单）。 |
| `excluded_files(files: list, doc: dict) -> list` | 源清单里被删除的图（**按源清单顺序**）——给弹窗的「已删除」视图展示。 |
| `page_source_stems(page: dict) -> list[str]` | 一页拼版两张源图的名字（去扩展名），按槽位顺序（右、左）。 |

#### `page_product_suffix(page: dict) -> str`

一页成品的**输出后缀**：源图全是 jpg/jpeg ⇒ ``.jpg``，否则 ``.png``。

用户 2026-10-17：「图片拼版，输入图片是 png，就输出 png，输入是 jpg，
输出也是 jpg」。

⚠️ 一页可能混着两种源图 ⇒ **任一张不是 jpg/jpeg 就出 png**：2026-12-16 起
成品统一写白底不透明，但后缀仍按用户口径随源图（jpg 源图才出 jpg；png 无损
且能保住后续手工编辑的透明底形态）。

#### `is_product_file(candidate: Path | str) -> bool`

这个文件是不是**拼版成品页**（``NNNN.png`` / ``NNNN.jpg``，4 位数字名）。

⚠️ 后缀认**两种**（用户 2026-10-17 起成品后缀随源图走）：只认 ``.png``
的话，"格式切换后上一轮多出来的页"会留在盘上，被第四步当成一页打进 PDF。
清扫（:func:`_sweep_stale`）与新鲜度判据都走这一个函数，别各写一套。

#### `normalize_page(page) -> dict | None`

把任意来源的一页拼版收敛成合法形状；不可修复时返回 None。

⚠️ 校验必须严：``rect`` 会直接喂给合成函数当落点，坏值（缺字段、0 宽、
非数字）会让合成抛异常或产出空图，而这份文档在用户的文档目录里、可被
外部编辑写坏。

⚠️ 老版本存过 ``"sheet": [w, h]``（有纸张的时代）。现在**忽略它**：
版面以两张图为准，纸张已经不存在了，读老任务照样能合成。

#### `normalize_doc(doc) -> dict`

整份文档收敛：``{"enabled", "pages", "removed"}``（永不为 None）。

``removed`` 是**旧版黑名单**（曾经在「选择拼版」弹窗里「删除图片」移出的图，
软删——文件不动，只是不再进入候选范围）。⚠️ **2026-11-16 起弹窗不再写它**
（两个页签连同「删除图片」一起取消，候选 = 所有没被页引用的图）：这里仍
原样保留，老任务读进来不丢数据，`:func:`remaining_files` 的行为也不变。
存字符串路径列表，去重保序；读老任务没有这个键时为空列表。

#### `page_label(index: int) -> str`

页序（0 起）→ 页码文案：``第1页`` / ``第12页`` / ``第100页``。

⚠️ 数字一律用**阿拉伯数字**（用户 2026-11-29：「文字改成 第xx页，其中 xx
不再用中文数字表示，而是用阿拉伯数字表示」）。早先写的是「第一页/第十二页」
——页数一多，中文数字又长又难扫，各步骤缩略图下方的页码尤其明显。

这里只是**界面文案**，不参与任何匹配；页码数字永远等于行号 + 1。

#### `remaining_files(files: list, doc: dict) -> list`

源清单里**还没被任何拼版页用过、也没被删除**的图片（顺序沿用源清单）。

「删除」是黑名单（``removed``，弹窗里用户主动移出选择范围的图），
不是删文件——恢复后重新回到候选范围。

---

## `desktop.services.imposition.fingerprint`

源码：[`desktop/services/imposition/fingerprint.py`](../../desktop/services/imposition/fingerprint.py)

拼版页的**内容签名**（纯函数，无 Qt）。

从 ``desktop/components/imposition/page_thumb.py`` 抽出（2026-12-17）：签名不
只是缩略图实体在用——后台合成的增量判据（``_stale_imposition_pages``）、子进程
合成服务（``services.imposition.compose_proc``）都靠同一份签名回答"这一页的内
容变过没有"。子进程不该为算个 sha1 拉起 PySide6，所以签名本体必须住在**无
Qt** 的模块里；``page_thumb`` 原地 re-export，既有 ``from … page_thumb import
page_signature`` 全部照旧。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `page_signature(page: dict) -> str \| None` | 一页拼版缩略图实体/成品页的**内容签名**；空页/不可修复页返回 ``None``。 |

#### `page_signature(page: dict) -> str | None`

一页拼版缩略图实体/成品页的**内容签名**；空页/不可修复页返回 ``None``。

签名覆盖：页内**有哪些文件**（含文件指纹）、版面（rect/rotation）。
任何一件变了签名就变——"要不要重算这一页"的判据就这一个。
⚠️ 唯一实现在这里：缩略图实体、成品增量合成、子进程合成服务都必须用
同一份函数，两边口径一岔就会出现"永远重算"或"永远不重算"。

---

## `desktop.services.imposition.images`

源码：[`desktop/services/imposition/images.py`](../../desktop/services/imposition/images.py)

源图尺寸/可见内容框的读取与编辑后的 rect 刷新。

从 ``desktop/services/imposition.py`` 拆出（2026-11-22）：只读图头/alpha，
不解码整页。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `image_size(path) -> tuple[int, int]` | 图片像素尺寸（读文件头，不解码整图）；读不到返回 (0, 0)。 |
| `invalidate_size(path) -> None` | 源图被外部覆盖（图片编辑器写回）后丢掉它的尺寸缓存。 |
| `image_content_bounds(path) -> tuple[int, int, int, int] \| None` | 源图**可见内容**框 ``(x, y, w, h)``；没有透明留白时返回 None。 |
| `refresh_rects_for_edited_source(doc: dict, path_text: str) -> bool` | 源图被编辑覆盖后，把文档里引用它的 ``rect`` 刷成**新图可见内容**的几何。 |

#### `invalidate_size(path) -> None`

源图被外部覆盖（图片编辑器写回）后丢掉它的尺寸缓存。

⚠️ :func:`image_size` 的缓存**只进不出**：编辑器把图旋转/裁剪后覆盖回
同一文件，不丢缓存的话后续 :func:`default_items` / :func:`refresh_rects_
for_edited_source` 读到的还是旧尺寸。

#### `image_content_bounds(path) -> tuple[int, int, int, int] | None`

源图**可见内容**框 ``(x, y, w, h)``；没有透明留白时返回 None。

⚠️ 为什么拼版要按"内容"而不是整张图摆框（2026-10-14 用户报障「弹窗
编辑保存后，拼版页图片与虚线框错位」）：图片编辑器的**裁剪移动**会把
位移编码成**透明边距**——像素图因此变大（实测 200×100 → 240×130），
可见内容缩在其中一个角上。若版面 rect 按整张图尺寸刷，画出来的虚线框
会把透明留白一并框进去（240×130），而图里看得见的只有 200×100 且偏离
中心 ⇒ 框比图大一圈、位置也偏，正是截图里的现象。

整幅不透明（普通扫描件）或读不出 alpha 时返回 ``None``＝"内容就是整
张图"，调用方按旧口径走，不改变既有版面。读图失败也返回 None。

#### `refresh_rects_for_edited_source(doc: dict, path_text: str) -> bool`

源图被编辑覆盖后，把文档里引用它的 ``rect`` 刷成**新图可见内容**的几何。

⚠️⚠️ 版面 ``rect`` 的宽高是**按源图像素**记的（见 :func:`default_items`）。
编辑器把图旋转 90°（宽高互换）或裁剪后**覆盖回同一文件**，旧 rect 就成了
压扁新图的"模子"：:func:`compose_page` 会把新图无条件 ``resize`` 回旧
宽高——旋转 90° 的图被横向压扁（3500px 的宽压进 2480px），既变形又
清晰度下降（用户 2026-10-10 报障："旋转后拼版里图片被压宽"）。

规则：宽高取新图**可见内容**的尺寸（见 :func:`image_content_bounds`——
裁剪移动会把位移编码成透明边距，按整张图刷会让虚线框比图大一圈，
2026-10-14 报障）。位置＝**旧 rect 中心 + 内容在画布内的偏移**，即

    ``new_rect = [旧中心 - 新内容尺寸/2 + 内容偏移, 新内容尺寸]``

两项各管一件事，互不干扰：

- **尺寸变化绕旧中心**（旋转 90°／纯裁剪）：图还待在用户摆的地方，按新
  形状向四周长开/收拢（2026-10-10「旋转后被压宽」的既有口径，保持不变）；
- **内容偏移量平移**（裁剪"移动"把位移编码成透明边距）：用户拖了 200px
  就整整平移 200px，大小不变。

⚠️⚠️ 偏移项**只能是内容框在画布里的左上角 ``(content_x, content_y)``**，
不要再减 ``整图尺寸/2``（2026-10-14 用户报障「向下移 200px 后图变大了」：
减掉半张图高把 200 砍成 100，rect 落在 Top1+100 ⇒ 顶部没跟着走、底部长
出 200px，看着就是"顶部与右图平齐、底部多出一截、左右不等高"）。
纯尺寸变化时内容偏移为 0，本式退化成既有的绕中心口径，不影响旧行为。
尺寸与偏移都没变（普通修饰）就一个字节都不动。返回是否有 rect 被改过
（调用方据此决定要不要落盘/刷视图）。

---

## `desktop.services.imposition.layout`

源码：[`desktop/services/imposition/layout.py`](../../desktop/services/imposition/layout.py)

版面项：默认并排/单图版面、编辑器回传写回、单图页加图。

从 ``desktop/services/imposition.py`` 拆出（2026-11-22）：纯几何与文档改写，
不读像素尺寸以外的东西（尺寸见 ``images``）。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `apply_editor_layout(items: list[dict], updates: list[dict]) -> set[str]` | 把双图编辑器回传的画布位置/尺寸写回对应页面项。 |
| `page_has_file(page: dict, path_text: str) -> bool` | 这一页的某张源图是否就是这个文件（形态无关比较）。 |
| `pages_having_file(pages: list, path_text: str) -> list[int]` | 哪些页用了这个源文件（页号列表）。 |
| `default_items(files: list) -> list[dict] \| None` | 两张源图 → **默认并排版面**（各按原始像素，不改动用户的图）。 |
| `make_page(sources: list) -> dict \| None` | 按**源清单顺序**取两张图造一页拼版版面。 |
| `single_items(file) -> list[dict] \| None` | 一张源图 → **单图版面**（整幅图 / 落单图专用：原始像素、不旋转）。 |
| `make_single_page(file) -> dict \| None` | 一张源图**自成一页**（整幅不拼、落单）：版面里只有一项。 |
| `append_item_to_page(items: list[dict], file) -> list[dict] \| None` | 单图页「新增图片」：把 ``file`` 并进当前页，返回**新的 items**。 |

#### `apply_editor_layout(items: list[dict], updates: list[dict]) -> set[str]`

把双图编辑器回传的画布位置/尺寸写回对应页面项。

编辑器用当前图像素系记录新画布原点，并以入口版面比例换算到页面
``rect``。更新携带源项序号与路径，避免页面或源清单变化时误改其他项。

#### `default_items(files: list) -> list[dict] | None`

两张源图 → **默认并排版面**（各按原始像素，不改动用户的图）。

``files`` 顺序即槽位顺序 ``[右槽, 左槽]``：左槽贴 x=0，右槽紧挨在它右边，
两者顶部对齐。古籍一页的两半通常同尺寸，摆出来就是标准对开。

尺寸读不到 / 少于两张时返回 None（调用方负责提示）。

#### `make_page(sources: list) -> dict | None`

按**源清单顺序**取两张图造一页拼版版面。

``sources`` 顺序即源清单顺序（序号小在前）；本函数把 ``sources[0]``
放进**右槽**、``sources[1]`` 放进**左槽**——这就是用户的口径
「序号排前面的在右侧，序号大的在左侧」。版面本身见 ``default_items``。

#### `single_items(file) -> list[dict] | None`

一张源图 → **单图版面**（整幅图 / 落单图专用：原始像素、不旋转）。

尺寸读不到返回 None（调用方负责跳过 / 提示）。

#### `append_item_to_page(items: list[dict], file) -> list[dict] | None`

单图页「新增图片」：把 ``file`` 并进当前页，返回**新的 items**。

槽位与摆放口径（用户 2026-09-30：单图页可以再导一张图拼成对页）：

- 原图是**左半幅**（文件名 ``-l``/``_l`` 结尾）→ 新图进**右槽**
  （``items[0]``），摆在原图**右边**；
- 其余（右半幅 / 整幅 / 无后缀）→ 新图进**左槽**（``items[1]``），
  摆在原图**左边**；
- 新图按**原始像素**进版面、顶边与原图对齐、紧贴原图边缘（用户可再
  拖动/缩放）；原图的版面（位置/大小/旋转）**原样保留**，不重排。

``items`` 不是恰好一项（只有单图页能加图）或尺寸读不到时返回 None，
调用方负责提示。

---

## `desktop.services.imposition.sources`

源码：[`desktop/services/imposition/sources.py`](../../desktop/services/imposition/sources.py)

源图的路径比较键与形态判定（左/右半幅、整幅、无侧半幅）。

从 ``desktop/services/imposition.py`` 拆出（2026-11-22）。判据唯一处仍是
文件名后缀（提交计划的 role 见 ``auto.source_kind``）。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `classify_source(path) -> str` | 源图形态：左半幅 / 右半幅 / 整幅（**判据唯一处：文件名后缀**）。 |
| `source_page_number(path) -> int \| None` | 源图**页号**：文件名开头的连续数字（``3-r`` → 3、``004-l`` → 4）。 |
| `same_path(left, right) -> bool` | 两个路径串是否指同一处文件（**形态无关**）。 |

#### `classify_source(path) -> str`

源图形态：左半幅 / 右半幅 / 整幅（**判据唯一处：文件名后缀**）。

自动拼版只能靠文件名认图——拼版侧读不到检测框，而第三步的落盘口径是
半幅页 ``<页号>-l`` / ``<页号>-r``、整幅页 ``<页号>``（见
``desktop.services.print_plan.plan_detect_submit_entries``）。

⚠️ 单栏书 / 窄页会把半幅的侧别归一化掉（产物仍叫 ``<页号>``），此时
文件名与整幅**无法区分**。那种页的形态必须由任务提交计划给出，见
:func:`source_kind`。

#### `source_page_number(path) -> int | None`

源图**页号**：文件名开头的连续数字（``3-r`` → 3、``004-l`` → 4）。

「不连续的图片不可以合并在一页」的判据。文件名不带数字前缀的图
（如 ``cover``）返回 None——永不参与配对，只能单独成页。

#### `same_path(left, right) -> bool`

两个路径串是否指同一处文件（**形态无关**）。

文档里存的是路径**原样字符串**，而"编辑器刚覆盖的那个文件"往往是从
``Path(...)`` 取出来的——Windows 上 ``Path`` 会把 ``/`` 翻成 ``\``，
大小写也可能有差异。拿字符串直接 ``==`` 比会**静默落空**（用户
2026-10-08 报的"预览弹窗里编辑完，拼版页还是老图"就是这个）。
比较前一律 ``normpath`` + ``normcase``；空串永远不相等（``Path("")``
会退化成 ``"."``，那是"还没选文件"，不是同一处）。

---

## `desktop.services.imposition_insert`

源码：[`desktop/services/imposition_insert.py`](../../desktop/services/imposition_insert.py)

拼版「插入 / 上传」的文件落点与成页规则（**纯数据，不碰 Qt**）。

用户 2026-11-16 的口径（左列缩略图右键「向前插入拼版 / 向后插入拼版」、以及
「选择拼版」弹窗里「自己上传图片」）：

- 插入用的图来自**两处**：上一节点给过来的候选池（原文件直接引用，不复制），
  以及用户**当场上传的本地图**（必须复制进任务目录，否则源文件一挪走，
  拼版成品就再也合不出来）；
- **同一张图片可以多次上传**（与「PDF排版 → 插入图片」同一套规范）：复制时
  重名避让，``x.png`` 第二次上传落成 ``x-1.png``，两次各自成页；
- 复制落点 ``<任务目录>/inserted/imposition/``（用户 2026-11-16）：不能放
  ``stages/`` 下——那层是阶段产物，``print_plan`` 会清理"本任务其它阶段的残留"，
  用户插进来的图会被当残留删掉；也不能与打印侧的 ``inserted/`` 混在一起，
  否则打印插进来的图会出现在拼版候选里；
- 上传过的图**一直是候选**：删掉拼版页之后，它们要能像上游图一样回到候选
  列表（见 :func:`uploaded_candidates`——扫的就是这个目录）。

⚠️ 本模块只做"算目标名 / 复制 / 列候选 / 成页 / 插入"这些纯函数，界面与日志
由宿主负责。

### 模块常量

| 名称 | 值 |
| --- | --- |
| UPLOAD_DIRNAME | `"inserted"` |
| UPLOAD_SUBDIRNAME | `"imposition"` |

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `upload_dir(task_dir: Path \| str) -> Path` | 拼版上传图的落点：``<任务目录>/inserted/imposition/``。 |
| `uploaded_candidates(directory: Path \| str \| None) -> list[Path]` | 某任务**曾经上传过、现在还在**的图片（拼版候选的一部分）。 |
| `resolve_chosen(chosen: list[dict], target_dir: Path \| str \| None) -> tuple[list[Path], list[str]]` | 把弹窗给的候选落成**可用的文件路径**。 |
| `pages_from_candidates(files: list) -> tuple[list[dict], list[str]]` | 候选图 → 拼版页：**每两张一页**、落单的单图一页（与选图弹窗同一配对口径）。 |
| `insert_pages_at(pages: list[dict], new_pages: list[dict], at: int) -> list[dict]` | 把 ``new_pages`` 插到 ``pages`` 的第 ``at`` 个位置（越界自动夹住）。 |

#### `upload_dir(task_dir: Path | str) -> Path`

拼版上传图的落点：``<任务目录>/inserted/imposition/``。

⚠️ 放**任务根目录**的兄弟目录、不进 ``stages/``：那一层是阶段产物，
``print_plan`` 会清理"本任务其它阶段的残留"，用户插进来的图会被当残留
删掉。也**不进上一步的目录**——那会让上一步的页面清单凭空多出一条。

#### `uploaded_candidates(directory: Path | str | None) -> list[Path]`

某任务**曾经上传过、现在还在**的图片（拼版候选的一部分）。

用户 2026-11-16：删掉拼版页之后，自己上传过的图要像上游图一样**回到候选
列表**（否则它就再也不出现了）。上传的图本就是复制进这个目录的，所以
"扫目录"= "列出所有上传过的图"；被页引用过的那些由调用方按
``used_source_files`` 减掉。

只收图片扩展名、按**自然页序**排（``utils.sort_utils.natural_sort_key``，
与全仓其它图片清单同一个排序键）。目录不存在返回空列表。

#### `resolve_chosen(chosen: list[dict], target_dir: Path | str | None) -> tuple[list[Path], list[str]]`

把弹窗给的候选落成**可用的文件路径**。

``chosen`` 是弹窗 :meth:`ImpositionPickerDialog.chosen_items` 的形状：
``[{"path": Path, "uploaded": bool}, ...]``（列表顺序 = 候选顺序）。

- ``uploaded=False``：源池里的图，**原样引用**（不复制、不动文件）；
- ``uploaded=True``：用户本次上传的图，复制进 ``target_dir`` 再引用。

返回 ``(文件路径列表, 失败说明列表)``。上传失败的那几张**跳过**（其余照常
插入）：一张图读不到不该让整次插入报废，但必须让用户在日志里看见。

#### `pages_from_candidates(files: list) -> tuple[list[dict], list[str]]`

候选图 → 拼版页：**每两张一页**、落单的单图一页（与选图弹窗同一配对口径）。

返回 ``(页列表, 读不出尺寸的文件名列表)``。读不到尺寸（文件被挪走/损坏）
的那张跳过，其余照常成页——这是既有行为（``make_page`` 返回 ``None``）。

#### `insert_pages_at(pages: list[dict], new_pages: list[dict], at: int) -> list[dict]`

把 ``new_pages`` 插到 ``pages`` 的第 ``at`` 个位置（越界自动夹住）。

返回**新列表**（不改入参）：宿主拿到它直接落盘，落盘失败时内存里的旧清单
还能原样再试一次。

---

## `desktop.services.print_plan`

源码：[`desktop/services/print_plan.py`](../../desktop/services/print_plan.py)

打印/提取条目的派生规则（纯函数，无 Qt 依赖，便于独立测试）。

这里的规则是 GUI 各阶段共享的「单一事实来源」：
- 提取缺页     → 续跑 extract 时的 pages 参数；
- 提交条目     → 「提交本次任务」的裁图条目派生；
- 待打印列表   → 第四步左侧列表的默认排序与持久化合并。

⚠️ 第四步**没有**"按当前参数临时合成"的规则：print 只排版前面步骤落盘的
成品图（检测提交裁好的图 + 去底色成品），见
``taskdetail.submit.SubmitMixin._build_print_effects``。

### 模块常量

| 名称 | 值 |
| --- | --- |
| ROLE_FULL | `"full"` |
| ROLE_HALF_LEFT | `"half-left"` |
| ROLE_HALF_RIGHT | `"half-right"` |
| ROLE_HALF_UNSIDED | `"half-unsided"` |
| RECT_ASPECT_TOLERANCE | `0.02` |

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `missing_extract_pages_spec(output_dir: Path, total: int) -> str \| None` | 提取输出目录中缺失的页码，压缩为 CLI pages 参数（如 "3,7-9"）。 |
| `plan_rembg_submit_entries(manifest_paths: list[Path], result_path_for, boxes_for, page_width_for=None, side_for=None, narrow_for=None, demote_for=None) -> list[dict]` | 预览结果 + 检测框 + border → 最终图片条目（**逐框一张**）。 |
| `entry_to_effect_spec(entry: dict, border) -> dict` | 提交条目 → worker 效果合成规格（run_print_stage/run_detect_submit_stage 用）。 |
| `plan_submit_job(spec: dict, size: tuple[int, int] \| None) -> dict` | 一条效果规格 → 单条合成作业（输出文件名 + 合成参数）。 |
| `plan_detect_submit_entries(manifest_paths: list[Path], boxes_for, single_column_book: bool=False, page_width_for=None, side_for=None, book_profile=None) -> list[dict]` | 「检测版框 → 提交本次任务」的裁图条目：**只裁标注过的版框**。 |
| `drop_foreign_stage_pages(pages: list[dict] \| None, source_dir: Path, stages_root: Path) -> list[dict]` | 从待打印清单里剔除「属于本任务**别的阶段**产物」的条目。 |
| `rect_fits_image(rect, image_size_px, rect_size_px=None) -> bool` | 这条逐页 rect 是否**还适用于当前这张图**（判据唯一处）。 |
| `stale_rect_pages(pages, size_for) -> list[dict]` | ``pages`` 里**图像已换、旧 rect 不再适用**的那几条（``[]`` = 全都还适用）。 |
| `ordered_page_record(entry: dict) -> dict` | 待打印条目 → ``print.json`` 的 ``pages[]`` 记录（顺序/标签 + 有则带逐页版面）。 |
| `plan_print_entries(rembg_files: list[Path], doc: dict \| None, size_for=None) -> tuple[list[dict], dict]` | 第四步待打印图片列表的规划。 |

#### `missing_extract_pages_spec(output_dir: Path, total: int) -> str | None`

提取输出目录中缺失的页码，压缩为 CLI pages 参数（如 "3,7-9"）。

页文件名以数字开头（0001.jpg / 0002.jpg …）。无缺失或 total 为 0
时返回 None（无需续跑）。

#### `plan_rembg_submit_entries(manifest_paths: list[Path], result_path_for, boxes_for, page_width_for=None, side_for=None, narrow_for=None, demote_for=None) -> list[dict]`

预览结果 + 检测框 + border → 最终图片条目（**逐框一张**）。

参数
----
manifest_paths   : 页面清单路径（stages/extract 内的页图片）
result_path_for  : (stem) -> Path|None，某页对应的源图
boxes_for        : (path_str) -> list，某页的检测框 [左框, 右框]
page_width_for   : (path_str) -> 页宽像素，用于算单宽框（``None``/0 时
    该页不会被判成单宽框）。
side_for         : (path_str) -> ``"left"``/``"right"``/None，用户在
    **半幅页**上指定的左右。给了指定就**不做**单栏归一化——那是用户在说
    「这页其实是某一边」（用户 2026-10-17），命名/拼版都要按左/右走。
narrow_for       : (path_str) -> bool，该页是否**窄于全书**（单页扫描）。
    为真且只检出一个框时退化成**单槽**（不拆 ``-l``/``-r``、不补另一栏），
    见 :func:`utils.book_layout.narrow_page_slots`。默认 ``None``＝不判断。
demote_for       : (path_str) -> list|None，全书统计得出的「整幅其实像半幅」
    改写结果（见 :func:`utils.book_layout.full_to_half_slots`）。返回非
    ``None`` 时用它替换 ``boxes_for`` 的原始槽位；``None``＝该页不命中，
    按原槽位走。默认 ``None`` = 不做这条修正（旧行为）。

派生规则（2026-10-22 起没有 area：**检测出几个框就裁几张图**）：
- 双框：拆 <页>-r / <页>-l 两条（古籍阅读顺序 r 在前）；
- 半幅漏检一侧：单条也保留左右身份（<页>-l / <页>-r，按缺失侧
  所在槽位判定）——否则产物叫 <页>.png，第四步拼版按文件名后缀判
  左右半幅时会把这页误当整幅（用户 2026-10-01 报）；
- 整幅内容(fullcontent)：单槽单框，label 就是页名（不拆），框原样裁剪；
- 单栏书：整本书只有一栏，页里不会有左页+右页，于是「单个宽框（≥60%
  页宽）的半幅页」被退化成**单槽**，直接继承整幅的语义；
- 无框：整页原图透传（条目不带 effect，``boxes`` 为空）。⚠️ 「检测版框 →
  提交」那一侧会把这类条目**过滤掉**（用户 2026-11-16：没标注的页不出图）。
最终按 CLI natural sort 排序（同页 r 在 l 前）。

每条条目额外带 ``role`` / ``page_class``（**提交计划**，用户 2026-10-23）：
``role`` 是产物在拼版里的身份，``page_class`` 是**归一化前**的检测形态。
⚠️ 单栏书/窄页把半幅退化成单槽后，产物名不带 ``-l``/``-r``，但
``role`` 仍记 ``half-unsided``——拼版据此识别"无后缀但可配对"的图。

#### `entry_to_effect_spec(entry: dict, border) -> dict`

提交条目 → worker 效果合成规格（run_print_stage/run_detect_submit_stage 用）。

``effect`` 里只有 ``boxes`` 与 ``border``——2026-10-22 起没有 area，几何
恒为「每个检测框各自剪一张图」（见 ``utils.box_geometry.build_output_layout``）。

#### `plan_submit_job(spec: dict, size: tuple[int, int] | None) -> dict`

一条效果规格 → 单条合成作业（输出文件名 + 合成参数）。

``size`` 是该条目图片的像素尺寸；``None`` 表示读不到文件头（坏图/被占用），
该作业记 ``names=[]``——执行端据此报「无法读取图片」，不静默丢页。

⚠️ 输出文件名规则（``{label}.jpg``；多画布 ``{label}-N.jpg``）**只在这里
一份**：检测提交裁图端（``desktop.stages.detect_stage``）与 worker 合成端
（``desktop.workers.preview_worker``）共用它，命名不会两处各写一套而漂移。

⚠️ ``region_canvas_specs`` 走**函数内延迟导入**：本模块整体是不依赖 Qt 的
纯逻辑（见模块 docstring），只有真要算输出张数时才拉进那份 Qt 几何实现。

#### `plan_detect_submit_entries(manifest_paths: list[Path], boxes_for, single_column_book: bool=False, page_width_for=None, side_for=None, book_profile=None) -> list[dict]`

「检测版框 → 提交本次任务」的裁图条目：**只裁标注过的版框**。

与 :func:`plan_rembg_submit_entries` 同一条规则，只有一处区别：合成源就是
**源页图自己**（这一步不产生中间结果图），所以 ``file`` 直接是那一页路径。

⚠️⚠️ **这里没有任何"补全"**（用户 2026-11-16）：「删除这条规则，没有版框
的不再进行补全，只裁剪出标注过的版框」。2026-10-23 那套「回溯占位」已整体
删除——漏检一侧的页不再按页中线镜像补另一栏，空白页不再按全书平均框尺寸
造一个框。派生结果只剩三条：

- **双框页**：``-r`` / ``-l`` 各一条；
- **单框页**：一条（半幅页保住 ``-l``/``-r`` 身份，即使用户只画了一侧；
  整幅/单栏/窄页用页名，``role=half-unsided`` 记"可配对的半幅"）；
- **一个框都没有的页**：**不出图**（没有可裁的东西）。

全书级归一化照旧，但它只决定"这一条叫什么、算不算可配对半幅"，**不补框**：
「整幅其实像半幅」修正（``demote_for``）、单宽框退单槽、窄页退单槽。

⚠️ ``page_width_for`` 仍然要传：单宽框/窄页两条归一化都靠页宽。

#### `drop_foreign_stage_pages(pages: list[dict] | None, source_dir: Path, stages_root: Path) -> list[dict]`

从待打印清单里剔除「属于本任务**别的阶段**产物」的条目。

⚠️ 为什么必须剔（2026-09-30 引入「图片拼版」时暴露）：``plan_print_entries``
的规则是「不在当前来源目录里的条目 = 用户手动插入的外部图片，原样保留」。
可第四步的来源会**切换**——拼版生效时用 ``stages/imposition``，否则用
``stages/rembg``。切过去之后，原先那一批还留在 ``print.json`` 里、又不在
新来源目录下，就会被当成"用户插入的图"**追加到列表末尾**：出 PDF 时
新旧两套整页全打进去（实测 2 页拼版 + 4 页去底色 = 6 页）。

判据写死在"路径是否落在本任务的 ``stages/`` 下"：同任务其它阶段的产物
永远是**上一轮来源**的残留，绝不可能是用户从磁盘上手动挑来的外部图片。
真正的外部图片（桌面/下载目录…）一律保留。

#### `rect_fits_image(rect, image_size_px, rect_size_px=None) -> bool`

这条逐页 rect 是否**还适用于当前这张图**（判据唯一处）。

背景（用户 2026-10-18）：「上一步的输出归上一步，当前步 PDF排版，页面效果都
要按相关参数来调整」。逐页 rect 是**用户在 A4 纸上摆出来的坐标**，它是按
**画它时那张图的几何**量出来的：图像一换（拼版成品重合成、去底色重提交、
编辑器回写），像素尺寸/宽高比就变了，再把旧框套上去 = 把新图**拉伸**进旧框
——A4 上的宽度与比例都是错的，本步参数（纸张/方向/边距/原比例）没起作用。

判据分两档（新数据优先）：

- ``rect_size_px``（画框时图像的像素尺寸，存在 ``pages[].rect_size`` 里）：
  **必须完全相等**。像素尺寸变了 ⇒ 页面 mm 与像素的换算比例已不同，旧框
  不再表达用户的意图（宽高比即使凑巧相同也不行）；
- 没有记录（老数据）：退到**宽高比**容差（:data:`RECT_ASPECT_TOLERANCE`）。
  宽高比一致 = 还是"同一张尺寸的图"；不一致 = 这张图已经换了（半页 →
  对开页之类），旧框不再有效。

读不到图像尺寸（文件刚被删/坏）时返回 ``True``（无从判断，保留用户排版）。

#### `stale_rect_pages(pages, size_for) -> list[dict]`

``pages`` 里**图像已换、旧 rect 不再适用**的那几条（``[]`` = 全都还适用）。

``size_for``：``(路径文本) -> (宽, 高) | None``；为 ``None``（调用方拿不到
尺寸，如 CLI）时一律返回空表——绝不能"读不到尺寸就当过期"，那会把用户
精心调过的版面全部误清。

返回项形如 ``{"file": …, "image": (宽, 高), "rect": [...]}``：调用方据此
写**"上一步更新了哪些图片"的记录**（日志/界面提示），并据此失效这些页的
缓存（旧版面、缩略图）。

#### `ordered_page_record(entry: dict) -> dict`

待打印条目 → ``print.json`` 的 ``pages[]`` 记录（顺序/标签 + 有则带逐页版面）。

字段：

- ``file`` / ``label``：条目身份（顺序就是列表顺序，拖动即改这里）；
- ``rect``：用户在 A4 纸上摆出来的坐标（mm），**有才写**（没有就走自动排版）；
- ``rotate``：逐图旋转角（度，顺时针为正，(-180, 180]），**非 0 才写**；
- ``rect_size``：**画这个框时那张图的像素尺寸**。它是"这张图的版面是按哪张图
  量的"的唯一凭据：图像后来被上游换掉（拼版成品重合成、去底色重提交）时，
  靠它判定旧框失效、改按当前 PDF排版参数重排（见 :func:`rect_fits_image`）。

⚠️ 落盘口径必须**唯一**：`print_list._save_print_order`（拖拽/删除后）与
`runner`（生成 PDF 前）都写这份记录，两处各拼一份字段迟早漂移——改了这里
两处跟着改。

#### `plan_print_entries(rembg_files: list[Path], doc: dict | None, size_for=None) -> tuple[list[dict], dict]`

第四步待打印图片列表的规划。

直接使用第三步「提交本次任务」产出的 stages/rembg 最终图片
（已按 area/border 合成），按古籍阅读顺序（cover/menu 优先、
同编号 r→l、数字自然序）排列。

列表不再使用源 PDF 缩略图，直接显示 rembg 最终图片本身；
print.json 仅持久化用户的拖动/删除/插入顺序。

``size_for``（可选）：``(路径文本) -> (宽, 高) | None``，读**当前**图片的
像素尺寸。给了它，逐页 rect 会先过一遍 :func:`rect_fits_image`——**这张图
已经不是画那个框时的那张**（被重合成/重提交换掉了）就不再套用旧框，让
``plan_print_page`` 按**当前参数**重新自动排版（用户 2026-10-18：
「上一步的输出归上一步，当前步 PDF排版要按相关参数来调整」）。
不给（默认）= 原样透传 rect，CLI/老调用方与既有往返语义一字不变。

返回 (entries, doc)。

---

## `desktop.services.rembg_export`

源码：[`desktop/services/rembg_export.py`](../../desktop/services/rembg_export.py)

singletask「去底色」导出目录的**标记**与白底→透明**副本**（纯函数，无 Qt）。

背景（用户 2026-10-13）：独立去底色页导出的成品是**白底** PNG（singletask
交付物口径），但独立拼图页拼版时白底图会互相遮挡、也没法自由挪动——任务
流程里拼版吃的是透明底的提交产物，独立页之间没这层衔接。所以：

1. 去底色独立页（``desktop/modules/rembg``）导出成功后，在输出目录写一个
   **标记文件**（:func:`write_marker`，出处唯一在本模块）；
2. 拼图页选源时，凡**父目录带标记**的图，先在 singletask 缓存区生成
   **透明底副本**（:func:`make_transparent_copy`，**原图绝不改动**），拼版
   用副本；
3. 没标记的目录（或散图）原样直用，不复制、不转换。

白底→透明的判据与编码形态**复用** ``utils.transparent_png``（第三步提交
产物同一套规则），不在这里另写一份。

### 模块常量

| 名称 | 值 |
| --- | --- |
| MARKER_NAME | `"guji_singletask_rembg.json"` |
| _COPIES_SUBDIR | `"rembg_transparent"` |
| _IMPOSITION_DISK_KEY | `"imposition"` |

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `marker_path(out_dir) -> Path` | 导出目录里的标记文件路径。 |
| `write_marker(out_dir) -> None` | 在去底色导出目录落标记（原子写；重复导出直接覆盖，内容幂等）。 |
| `is_marked(directory) -> bool` | 目录是否带去底色导出标记。 |
| `split_marked(images: list[Path]) -> tuple[list[Path], list[Path]]` | 把源图清单按**父目录有无标记**分成两堆（各自保持原顺序）。 |
| `copies_dir() -> Path` | 透明底副本的缓存根：``singletask/imposition/rembg_transparent/``。 |
| `transparent_copy_path(source) -> Path` | 一张白底图对应的**透明底副本**缓存路径（只算路径，不落盘）。 |
| `make_transparent_copy(source, target) -> None` | 把一张白底图转成**透明底 PNG** 写到 ``target``（原图绝不动）。 |

#### `split_marked(images: list[Path]) -> tuple[list[Path], list[Path]]`

把源图清单按**父目录有无标记**分成两堆（各自保持原顺序）。

返回 ``(普通原图, 需转透明的图)``。散图（不在任何导出目录里）永远落
在普通堆——没有标记就不复制副本（2026-10-13 用户口径）。

#### `transparent_copy_path(source) -> Path`

一张白底图对应的**透明底副本**缓存路径（只算路径，不落盘）。

文件名带**源指纹**（名字 + 大小 + mtime）：源图被编辑覆盖过 ⇒ 指纹变
⇒ 得到新副本路径，旧副本自然弃用（与页面缩略图实体同一套失效思路）。

#### `make_transparent_copy(source, target) -> None`

把一张白底图转成**透明底 PNG** 写到 ``target``（原图绝不动）。

判据与编码复用 ``utils.save_white_as_transparent``：像素全白的点 α=0
（RGB 保持 255），其余逐位不变。输入若是带 alpha 的 RGBA，先按白底
压平再判——去底导出恒为白底图，这里只是兜底。

---

## `desktop.services.rembg_groups`

源码：[`desktop/services/rembg_groups.py`](../../desktop/services/rembg_groups.py)

去底色全局阈值的**跨图分组**：同页左右裁图合并计算、共享一个阈值。

用户 2026-10-25 口径：

> 去底色全局方法计算阈值是一页中左右版框内部进行计算的，比如
> ``35-l.jpg, 35-r.jpg``；如果某一页有 ``xx-l, xx-r``，那么合在一起计算阈值，
> 并把阈值应用在 xx 拆出来的两张图片。

分组依据**不是文件名猜的**，而是「当前去底色节点在流程上游最近的 detect
节点」写出的 ``boxes.json`` 提交计划（``entry["plan"]["outputs"]``）：

- ``label``：产物名（``35-l`` / ``35-r`` / ``35``）；
- ``placeholder``：占位图标记——占位图**不参与**合并，自己单独计算阈值；
- ``role``：拼版身份（这里只用于区分半幅/整幅，不参与阈值计算）。

只有同页左右两张**都真实存在**（非占位）且用同一个全局算法时才共享阈值；
占位图、局部算法、算法不一致都回落逐图计算。

没有 ``boxes.json``（自定义流程没有 detect、独立模块页、CLI）时按**逐图**
处理，行为与改造前完全一致。本模块不依赖 Qt，worker 子进程与实时预览共用。

### `class GroupMember`

一张去底色输入图在分组里的身份。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `strip_side_suffix(label: str) -> str` | ``35-l`` / ``35-r`` → ``35``；没有后缀（整幅/半幅无侧）原样返回。 |
| `load_plan_labels(boxes_path: str \| Path \| None) -> dict[str, dict]` | 读 ``boxes.json`` 的提交计划 → ``{产物名: {page, placeholder, role}}``。 |
| `group_files(files, boxes_path: str \| Path \| None=None) -> list[list[GroupMember]]` | 把输入图按「源页」分组；没有 ``boxes_path`` 时每张图各自一组。 |
| `group_of(files, target: str \| Path, boxes_path: str \| Path \| None=None) -> list[GroupMember]` | 在 ``files`` 里找 ``target`` 所在的分组（实时预览用）。 |

#### `load_plan_labels(boxes_path: str | Path | None) -> dict[str, dict]`

读 ``boxes.json`` 的提交计划 → ``{产物名: {page, placeholder, role}}``。

只认 ``entry["plan"]["outputs"]``（「提交本次任务」写入的结构）。旧任务
没有 plan，返回空表，调用方自然回落到逐图处理。

#### `group_files(files, boxes_path: str | Path | None=None) -> list[list[GroupMember]]`

把输入图按「源页」分组；没有 ``boxes_path`` 时每张图各自一组。

同一页的 ``35-l`` / ``35-r`` 落进同一组（键是计划里的**源页名**）；
计划里查不到的图单独成组——**不按后缀硬配对**，避免把来历不明的图
与占位规则混在一起。

---

## `desktop.services.rembg_live`

源码：[`desktop/services/rembg_live.py`](../../desktop/services/rembg_live.py)

去底色参数实时调整的**单页重算**。

用户口径（2026-12-12，取代 2026-11-04 那版）——落点看**本步跑成功过没有**：

- 已经成功执行过 ⇒ 单页结果**直接覆盖** ``stages/rembg[~节点]/<页名>.png``
  （加刷第四步缩略图与 ``rembg_methods`` 侧车）。这就是"更新这一页"：
  切到下一步 / 拼版看到的是同一份新图；
- 还没成功执行过 ⇒ 只落 ``tasks/<任务号>/preview/rembg[~节点]/<页名>.png``
  （草稿，见 ``store.rembg_preview_dir``）：下游此时本来就没有输入（"上一步
  执行，下一步才有数据"），也不该冒出半套没人执行过的图。

落点由宿主（``pages/taskdetail/rembg_live.py::_live_output_dir``）决定，本模块
只负责"给它一个目录就按同一口径算 + 写"。

计算口径与正式阶段同源（``utils.rembg_page`` + ``utils.save_white_as_transparent``）。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `render_page(image_path: str, args: dict, out_dir: str \| Path, thumb_dir: str \| Path \| None=None) -> str` | 单页整图去底色 → 写草稿（``out_dir``），返回结果路径。 |

#### `render_page(image_path: str, args: dict, out_dir: str | Path, thumb_dir: str | Path | None=None) -> str`

单页整图去底色 → 写草稿（``out_dir``），返回结果路径。

⚠️ 写入走「同目录 ``.part`` + ``os.replace``」：草稿会被当前查看器读到，
直接 ``Image.save`` 会让人读到半截 PNG。``.part`` 后缀不在
``IMAGE_SUFFIXES`` 里，也不会被当成一页。

``thumb_dir``：仅正式产物目录才传（第四步缩略图属于下游数据，草稿不写）；
``rembg_methods`` 侧车同理——草稿目录不是 ``stages/`` 下的目录，
``rembg_methods_path`` 返回 None，天然不写。

---

## `desktop.services.stale_chain`

源码：[`desktop/services/stale_chain.py`](../../desktop/services/stale_chain.py)

跨阶段「上游重新执行 → 下游产物已过期」的判定（纯函数，无 Qt 依赖）。

只看**成功运行的时间戳链**：某个下游阶段最近一次成功运行，比它的前置阶段里
某一个的最近一次成功运行还旧 → 这个下游产物可能已经不是最新参数下的结果。

⚠️ 只做判定，不做任何动作：**不自动重跑、不删产物、不改参数**。界面据此给一句
提示（第四步状态行 + 主按钮高亮），要不要重跑由用户决定。

⚠️ 不比对参数。参数级的"待更新"另有专门机制（见 `submit_state.py`：
检测 → 提交本次任务的 new_version / preview_stale），本模块只回答
"上游又跑过一次、而下游还是那之前的产物吗"。

另有一类**不是**时间戳的过期：第四步「PDF排版」的取图来源可以整体换掉
（勾上「图片拼版」后从去底色产物改成拼版产物）。换来源之后磁盘上那份 PDF
就属于旧数据了——由 :func:`print_source_switched` 判定（比对运行记录里
记下的来源，而不是时间）。

还有一类是**同一个来源目录内部的内容变化**（拼版里删掉/重排一页 ⇒ 成品页
重新编号重存），来源阶段一个字都没变，:func:`print_source_switched` 看不见——
由 :func:`print_input_changed` 判定（比对取图目录的**内容指纹**）。

### 模块常量

| 名称 | 值 |
| --- | --- |
| TIMESTAMP_TOLERANCE_S | `2.0` |

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `latest_success(records) -> dict \| None` | 一组运行记录里最近一次**成功**的那条（按 finished_at 取最大）。 |
| `upstream_from_diagram(diagram) -> dict[str, tuple[str, ...]]` | 按**流程图**算"下游阶段 → 它的上游阶段"（替代写死的 :data:`UPSTREAM`）。 |
| `stale_upstream(runs: dict, upstream: dict \| None=None) -> dict[str, dict]` | runs（``{阶段: [记录, ...]}``）→ 过期判定 ``{下游阶段: 详情}``。 |
| `print_source_switched(runs: dict, current_source: str) -> bool` | 已生成的 PDF 是不是在**换了取图来源之后**生成的（旧数据）。 |
| `print_input_changed(runs: dict, current_mark) -> bool` | 已生成的 PDF 是不是在**取图目录内容变化之前**生成的（旧数据）。 |

#### `latest_success(records) -> dict | None`

一组运行记录里最近一次**成功**的那条（按 finished_at 取最大）。

失败/中断的跑动不算数：它们没产出可用于比对的产物。

#### `upstream_from_diagram(diagram) -> dict[str, tuple[str, ...]]`

按**流程图**算"下游阶段 → 它的上游阶段"（替代写死的 :data:`UPSTREAM`）。

⚠️ 为什么必须按图算：用户改了流程（加一步、去掉一步、换分支）之后，写死的
链会把不相干的步骤算成上游（提示"上游已重新执行"却指错人），或者漏掉真正
影响它的那一步。判定用的链必须与驱动用的图是同一份。

``diagram`` 只要求有 ``stage_order()`` 与 ``upstream_stages(stage)``
（鸭子类型）——本模块是纯函数，**不 import desktop 包**。

#### `stale_upstream(runs: dict, upstream: dict | None=None) -> dict[str, dict]`

runs（``{阶段: [记录, ...]}``）→ 过期判定 ``{下游阶段: 详情}``。

详情：``{"stage": 更新了的上游阶段, "upstream_at": ts, "downstream_at": ts}``。
下游**从未成功过**时不判过期——那种情况界面本来就在说"未执行"，再叠一句
"已过期"只会让人困惑。

``upstream`` 不给就用 :data:`UPSTREAM`（写死的那份，只适合"没有任务/读不到
流程图"的兜底）；有任务时应传
:func:`upstream_from_diagram` 的结果，让判定跟着**本任务的流程图**走。

#### `print_source_switched(runs: dict, current_source: str) -> bool`

已生成的 PDF 是不是在**换了取图来源之后**生成的（旧数据）。

用户 2026-10-03 的口径：

> 任务详情里面如果启用了拼版，则最后一步生成 pdf 的数据来源就是拼版，
> 如果之前流程里面没有启用拼版，但是生成了 pdf，此时再次启用拼版，
> 则生成 PDF 的数据要来源于拼版，旧的数据不显示

所以第四步要能回答"磁盘上那份 PDF 还是当前来源下的产物吗"——不能
变了来源还让用户下载/预览上一轮的去底色 PDF，那正是"旧数据"。

判据：最近一次**成功**的 print 运行记录里存了当时的取图来源
（``parameters["source_stage"]``，见 runner 注入），与当前来源不同即过期。

- 下游从未成功过 → 不判过期（界面本来就说"未执行"）；
- 老任务的记录里没有 ``source_stage``（本字段引入前生成的）→ **不判过期**，
  宁可少提示也不凭空说用户的 PDF 有问题。

#### `print_input_changed(runs: dict, current_mark) -> bool`

已生成的 PDF 是不是在**取图目录内容变化之前**生成的（旧数据）。

用户 2026-10-22（任务 0014 报障）：

> 「拼版里删了一张图片，然后在 PDF排版那里，那一页图片还在」

拼版成品重存（删页会把它后面所有页重新编号重写，并清扫多余的页号）之后，
磁盘上那份 PDF 读的还是旧图——与"换了取图来源"是同一类"旧数据"，只是变化
发生在**同一个来源目录内部**，:func:`print_source_switched` 比的是阶段 key，
一个字都没变因而看不出来。

判据：最近一次**成功**的 print 运行记录里存了当时的取图目录内容标记
（``parameters["source_mark"]``，见 runner 注入的
``print_source_dir + dir_content_signature``），与当前标记不同即过期。

- 下游从未成功过 → 不判过期（界面本来就说"未执行"）；
- 老任务的记录里没有 ``source_mark``（本字段引入前生成的）→ **不判过期**，
  宁可少提示也不凭空说用户的 PDF 有问题；
- 当前标记取不到（目录不存在）→ 同样不判（无从比较）。

---

## `desktop.services.submit_state`

源码：[`desktop/services/submit_state.py`](../../desktop/services/submit_state.py)

「提交本次任务」按钮的版本状态机（纯函数）。

2026-10-22 起只服务第二步「检测版框」（检测 → 提交裁图）：去底色已收成
单一步动作，不再有提交/预览。状态语义见 :func:`submit_version_state`。

### 模块常量

| 名称 | 值 |
| --- | --- |
| PREVIEW_STALE | `"preview_stale"` |
| NEW_VERSION | `"new_version"` |
| UP_TO_DATE | `"up_to_date"` |
| NO_PREVIEW | `"no_preview"` |
| DEFAULT_SUBMIT_PARAM_KEYS | `()` |

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `submit_version_state(preview_run: dict \| None, submit_run: dict \| None, panel_args: dict, preview_param_keys, submit_param_keys=DEFAULT_SUBMIT_PARAM_KEYS) -> str` | 提交按钮版本状态： |

#### `submit_version_state(preview_run: dict | None, submit_run: dict | None, panel_args: dict, preview_param_keys, submit_param_keys=DEFAULT_SUBMIT_PARAM_KEYS) -> str`

提交按钮版本状态：

- no_preview   ：从未成功检测（或最近一次失败/中断）→ 禁止提交；
- preview_stale：面板参数相对最近一次成功检测已修改（当前无参数，恒不触发）；
- new_version  ：检测有新版本（重新检测过、或参数已改），
                 裁图产物落后于检测 → 提示需要提交；
- up_to_date   ：裁图产物已是最新检测结果。

---

## `desktop.services.yolo_prewarm`

源码：[`desktop/services/yolo_prewarm.py`](../../desktop/services/yolo_prewarm.py)

YOLO 预加载：程序启动 / 进任务详情页后，只在 GUI 空闲时后台热模型。

## 为什么

「检测版框」真正执行时，常驻 YOLO 服务若还没载模型，第一页要白等约 5 秒
（frozen 下 `import torch` + 首次 `YOLO(weights)`）。用户点「执行」之前通常
已经进过详情页、在页面里停留了一阵——这段时间足够后台把模型热好，等他真点
「执行」时服务里早就是现成的。

## 设计口径（用户 2026-10-13）

1. **加载条件**：两条入口——
   - **启动预热**：``desktop/app.py::main`` 启动后排程检查，不必先进入「检测版框」；
     只有前台应用连续 30 秒无输入、且没有模态窗口时，才开始真正加载；
   - **详情页预热**：本任务流程图里有「检测版框」节点，**且**这一步从没
     执行过（跑过一次就只探测）。判定收在纯函数 :func:`detect_pending` 里，
     可脱离页面单测。
2. **全局只加载一次**：本会话只做一次真正的预热（:func:`claim_prewarm_slot`
   的槽位语义）；之后每次进任务详情只做一次**轻量探测**（向服务发一条
   ``status``，不拉起、不加载）。
3. **不影响主线程 / 让出 CPU**：
   - 主线程只做毫秒级的条件判定与 ``QTimer.singleShot`` 排程；
   - 重活（拉起服务、torch 导入、载模型）全部发生在**常驻服务子进程**里，
     Windows 降低进程优先级；Linux 预热时限制为一个 CPU，真检测开始时恢复
     原 CPU affinity（见 ``functions/yolo_service.priority``）；
   - 调度线程只是 socket 收发，OS 阻塞等待，不占 CPU；
   - **与详情页预热、字体扫描共用一条串行队列**
     （``desktop.services.background_tasks``，用户 2026-11-29）：三件后台活
     同一时刻只跑一件，本项排第二（详情页预热之后、字体扫描之前）。
4. **失败无声**：预加载是体验优化，任何失败（服务起不来、权重缺失、Qt
   环境缺失）都只写服务日志，绝不影响进页面，也绝不回落到 GUI 主进程内
   加载模型（那会违反「GUI 主进程禁重依赖」）。

⚠️ 与常驻服务生命周期的关系（用户 2026-11-03 口径）：服务在**一个 GUI 会话内**
常驻、模型只加载一次——重复执行检测只发 ``warmup``/``status`` 复用现成模型
（服务端 ``was_loaded`` 为真时 ``model_load_seconds`` 恒为 0，不再重载）。
**GUI 退出时** ``desktop/app.py`` 主动调 ``shutdown_service()``，所以重启程序会
重新加载（启动预热把这笔开销提前到空闲档口）。**数据包更新**则由
``data_package_worker`` 先关服务释放旧权重句柄、切 sidecar、再重新热起新模型。
只有显式设 ``GUJI_YOLO_TTL`` 才有空闲自退（测试/排障用）。

### 模块常量

| 名称 | 值 |
| --- | --- |
| PREWARM_DELAY_MS | `2000` |
| PREWARM_IDLE_SECONDS | `30.0` |
| PREWARM_TIMEOUT_S | `180.0` |
| PROBE_TIMEOUT_S | `15.0` |

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `detect_pending(slots, detect_state: dict \| None) -> bool` | 预加载条件：流程里有「检测版框」节点，且这一步没执行过。 |
| `claim_prewarm_slot() -> str \| None` | 领取本会话的排程槽位：第一次 ``"prewarm"``，之后 ``"probe"``。 |
| `request_prewarm(delay_ms: int=PREWARM_DELAY_MS) -> None` | 进任务详情页时调用（**主线程**，条件已由页面核过）。 |
| `prewarm_ready() -> bool` | 队列的就绪判据：现在可以让 YOLO 开始在后台载模型了吗。 |

#### `detect_pending(slots, detect_state: dict | None) -> bool`

预加载条件：流程里有「检测版框」节点，且这一步没执行过。

``slots``：本任务流程的槽位表（``store.task_slots`` / 页面 ``flow_slots``，
元素带 ``step`` 属性——鸭子类型访问，不 import 页面层的东西）；
``detect_state``：``store.stage_states(task_id)["detect"]``（无记录时
传 ``None`` 或让页面直接取，``stage_states`` 的静态键永远存在）。

「没执行过」= runs.json 里没有这一步的任何记录（status 停在 pending、
done/total 为 0、completed 为 False）。执行过哪怕失败/中断都算执行过
——那时模型多半已经就绪，或用户在走整页兜底，都轮不到预加载。

#### `claim_prewarm_slot() -> str | None`

领取本会话的排程槽位：第一次 ``"prewarm"``，之后 ``"probe"``。

纯逻辑、锁内一次判定，调用方据此决定起哪条后台线（自测直接驱动它
验证「全局只加载一次、二次只检测」）。返回 ``None`` 不会发生——每次
进入详情页至少值得探测一次；将来若要限频在这里改。

#### `request_prewarm(delay_ms: int=PREWARM_DELAY_MS) -> None`

进任务详情页时调用（**主线程**，条件已由页面核过）。

第一次：延迟 ``delay_ms`` 后把「预热」登记进后台队列；之后：只登记
「轻量探测」。真正的启动时机由队列统一安排——它与详情页预热、字体扫描
串行（用户 2026-11-29：后台活也要有先后，同一时刻只跑一件）。

没有 Qt 环境时放弃预热：不能为体验优化影响正常操作。

#### `prewarm_ready() -> bool`

队列的就绪判据：现在可以让 YOLO 开始在后台载模型了吗。

⚠️ 没有输入监护器（离屏自测、CLI）时**放行**：与队列化之前"没有监护器就
不设空闲门槛"的口径一致，否则自测里永远等不到预热。

---

## `desktop.settings.config`

源码：[`desktop/settings/config.py`](../../desktop/settings/config.py)

应用级偏好设置：qfluentwidgets 的 ``QConfig`` + 本程序自己的配置项。

用户 2026-10-16 指名的做法（qfluentwidgets 的 Config 文档）：配置项声明成
``ConfigItem``，读写交给库自带的全局 ``qconfig``，界面侧用 ``SettingCard``
直接绑配置项（见 :mod:`desktop.settings.page`）。

**与项目约定的接口只有一个**：配置文件的位置。qconfig 默认写
``config/config.json``——那是**相对当前工作目录**的路径，开发期会把文件写进
仓库根、打包后可能落到安装目录（只读）。所以这里用 ``qconfig.load(file, cfg)``
把它指到数据根目录（``<数据根>/config.json``，与 ``tasks/`` 同级；默认根是
``~/Documents/gujitools``，可在设置页改），
与其它状态文件放在一起。

⚠️ **``qconfig.load`` 全程序只调一次**：它把全局 ``qconfig`` 的存取/落盘
整体转交给传进去的实例，重复调用等于把内存里的改动丢掉重读磁盘。

### 模块常量

| 名称 | 值 |
| --- | --- |
| CONFIG_FILENAME | `"config.json"` |

### `class AppConfig(QConfig)`

本程序的应用级配置项。

⚠️ **必须是 ``QConfig`` 的子类、且配置项写成类属性**：``qconfig.load``
与 ``save`` 都靠 ``dir(cls)`` 把 ``ConfigItem`` 找回来落盘。写成实例属性
的话存得进去、读不回来。

新增一个开关 = 在这里加一个 ``ConfigItem`` + 在设置页摆一张
``SwitchSettingCard``（绑上它即可，读写/落盘全免）。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `config_path() -> Path` | 配置文件路径：数据根目录下的 ``config.json``。 |
| `app_config() -> AppConfig` | 取应用配置（首次调用时从磁盘载入；重复调用返回同一个实例）。 |
| `auto_update_app() -> bool` | 启动时是否自动下载程序新版本（默认关）。 |
| `auto_update_data() -> bool` | 启动时是否自动下载并替换数据包（默认关）。 |
| `yolo_annotation() -> bool` | 是否启用 YOLO 标注（「导出YOLO标注」按钮的显示条件之一）。 |
| `show_history() -> bool` | 各步骤右栏是否显示「执行记录」（默认**不显示**，用户 2026-11-16）。 |
| `advanced_rembg() -> bool` | 是否启用「高级去底色」（默认关：不显示预处理/后处理）。 |
| `open_dir() -> Path` | 文件选择框的起始目录：上次选过的目录优先，否则 ``~/Documents``。 |
| `remember_open_dir(path: str \| Path) -> None` | 记住用户刚用过的目录（文件取其所在目录，目录取自身）。 |

#### `app_config() -> AppConfig`

取应用配置（首次调用时从磁盘载入；重复调用返回同一个实例）。

⚠️ 不能写成"模块导入时载入"：本模块会被**未建窗口**的路径碰到（自测、
将来可能的批处理入口），导入期读写文件是不该有的副作用。

#### `open_dir() -> Path`

文件选择框的起始目录：上次选过的目录优先，否则 ``~/Documents``。

记忆值失效（目录被删/移动硬盘没插）时静默回落到
:func:`desktop.utils.files.default_open_dir`，不抛异常。

#### `remember_open_dir(path: str | Path) -> None`

记住用户刚用过的目录（文件取其所在目录，目录取自身）。

下次文件对话框从 :func:`open_dir` 起步。目录不存在/路径为空时不动配置。

---

## `desktop.settings.location`

源码：[`desktop/settings/location.py`](../../desktop/settings/location.py)

「存储位置」的**纯逻辑**：新目录合法性检查与整目录迁移。

设置页只负责弹窗与进度条，真正的规则放这里（可脱离 Qt 自测）：

- :func:`guard_destination` —— 目标目录不能是当前目录本身、它的子目录或
  它的上级目录（最后一条防"把 ``guji`` 里的东西散进上级目录"，也防
  "目标里还套着源目录"这种复制后自己复制自己的怪路径）；
- :func:`plan_migration` —— 先扫一遍要复制哪些文件（给进度条总数）；
- :func:`migrate_data` —— 按计划逐个 ``copy2``，可取消、可上报进度。

⚠️ 迁移是**复制**，不是剪切：旧目录原样保留。这样用户在设置里改错位置、
或中途取消，原来的数据都还在，随时能改回去。

### `class MigrationCanceled(Exception)`

用户点了进度条上的「取消」。调用方应保留**旧存储位置**不变。

### `class MigrationPlan`

一次迁移的清单：``files`` 每项是 ``(源文件, 目标文件, 字节数)``。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `total_files() -> int` | — |
| `total_bytes() -> int` | — |

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `resolve_data_root(selected) -> Path` | 把「用户在文件对话框选的目录」换算成**真正的数据根**。 |
| `guard_destination(source, destination) -> str \| None` | 检查新存储位置能否使用；返回中文原因，能使用返回 ``None``。 |
| `destination_has_content(destination) -> bool` | 目标目录里是否已经有东西（有的话迁移会覆盖同名文件，要先提示）。 |
| `plan_migration(source, destination) -> MigrationPlan` | 扫出 ``source`` 下所有文件，映射到 ``destination`` 的对应相对路径。 |
| `migrate_data(plan: MigrationPlan, on_progress=None, should_cancel=None) -> tuple[int, int]` | 执行迁移，返回 ``(已复制文件数, 已复制字节数)``。 |
| `copy_file_if_missing(source, destination) -> bool` | 把单个文件复制到目标（目标已存在则**不动**）；返回是否复制了。 |

#### `resolve_data_root(selected) -> Path`

把「用户在文件对话框选的目录」换算成**真正的数据根**。

数据根始终由 ``gujitools`` 文件夹包裹：选 ``D:\备份`` ⇒
``D:\备份\gujitools``；但如果选的目录本身就叫 ``gujitools``（用户直接
选中了那个文件夹），就沿用它，不再套一层 ``gujitools\gujitools``。
旧目录名 ``guji`` 也视为数据根本身（兼容老数据，不再套一层）。

#### `plan_migration(source, destination) -> MigrationPlan`

扫出 ``source`` 下所有文件，映射到 ``destination`` 的对应相对路径。

⚠️ 只扫**文件**（空目录不复制也无所谓）；不跟随目录软链，
避免把别处的整棵树拖进来。

#### `migrate_data(plan: MigrationPlan, on_progress=None, should_cancel=None) -> tuple[int, int]`

执行迁移，返回 ``(已复制文件数, 已复制字节数)``。

:param on_progress: ``(index, total, relative_name)`` 回调（从 1 开始）。
:param should_cancel: 返回 True 时抛 :class:`MigrationCanceled`。
    取消**不会**回滚已复制的文件（复制操作无法原子撤销），调用方应提示
    "新目录里可能留下部分文件、但位置未切换"。

⚠️ 按文件粒度复制而不是整棵 ``copytree``：既能报进度，也能让用户在
中途取消（一本书几百页缩略图时，整棵复制会长时间没有反馈）。

---

## `desktop.settings.page`

源码：[`desktop/settings/page.py`](../../desktop/settings/page.py)

设置页（左侧栏底部「设置」进的那一页）。

用户 2026-10-16：

> 1. 左侧栏开启设置菜单；2. 菜单里面有「启用开发者模式」胶囊；
>    开发者模式下有各种选项（目前只有 a. 是否启用YOLO标注）。

界面照 qfluentwidgets 的设置页范式（用户给的 SettingCard 参考）：一张
``SettingCard`` = 一行「图标 + 标题 + 说明 + 右侧控件」，多张归进一个
``SettingCardGroup``。开关用 ``SwitchSettingCard``，它**直接绑配置项**
（``configItem=…``）——勾选即落盘，本页不自己存值。

用户 2026-11-17：「启用YOLO标注」不再挂在开发者模式下——**开发者分类整个
删除**（连同「启用开发者模式」开关），YOLO 标注挪进「功能」分组，常显；
2026-12-01 该分组改名「实验功能」，YOLO 说明文字移到选项正下方并精简。

### `class SettingsPage(QWidget)`

设置页：存储位置、自动更新与界面功能开关。

⚠️ 页面**没有**自己的导航条目概念——它由壳层（``desktop/shell.py``）
挂在导航栏底部并切页，与各步骤的独立模块页是两回事（模块页来自
``MODULES`` 注册表，那一条链不许被本页污染）。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(parent=None)` | 建页头 + 设置卡片组（配置项绑在卡片上，本页不另存值）。 |
| `change_storage_location() -> None` | 选上级目录（自动补 ``gujitools``）→ 问是否迁移 → 切换 → 重启。 |

##### `change_storage_location() -> None`

选上级目录（自动补 ``gujitools``）→ 问是否迁移 → 切换 → 重启。

用户 2026-11-03：「设置增加存储位置选项，默认 ~/Documents/gujitools，
可以更改；选择新目录询问是否将旧数据迁移到新目录，并告知不迁移会
丢失数据，同意迁移则迁移数据」；同日追加「迁移到某个位置后，还是
需要 gujitools 目录包裹」。

---

## `desktop.shell.constants`

源码：[`desktop/shell/constants.py`](../../desktop/shell/constants.py)

导航壳层的尺寸常量与路由键。

### 模块常量

| 名称 | 值 |
| --- | --- |
| NAV_COMPACT_WIDTH | `48` |
| NAV_WIDTH | `200` |
| NAV_MIN_EXPAND_WINDOW | `720` |
| ROUTE_TASKS | `"tasks"` |
| ROUTE_DETAIL | `"detail"` |
| ROUTE_CREATE | `"create"` |
| ROUTE_FLOW | `"flow"` |
| ROUTE_SETTINGS | `"settings"` |
| ROUTE_MODULES | `"modules"` |

---

## `desktop.shell.create_flow`

源码：[`desktop/shell/create_flow.py`](../../desktop/shell/create_flow.py)

创建任务页 / 快速任务 / 流程编辑页。

### `class CreateFlowMixin`

创建任务页与任务流程编辑页的切页。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `create_page()` | 创建任务页（惰性构造；外部截图/自测按这个属性取）。 |
| `open_create() -> None` | 打开「创建任务」二级页（列表页的「创建任务」按钮走这里）。 |
| `quick_task(path: str) -> None` | 「快速任务」（菜单 文件 → 快速任务）：拿一个 PDF **直接建任务**。 |
| `flow_page()` | 任务流程编辑页（惰性构造）。 |
| `open_flow(task_id: str) -> None` | 打开某个任务的流程编辑页（详情页页头按钮走这里）。 |

##### `open_create() -> None`

打开「创建任务」二级页（列表页的「创建任务」按钮走这里）。

⚠️ **每次进入都复位**（用户 2026-10-06："上一次创建任务信息没有清理"）：
本页是**惰性单例**（建一次就长期留着），不复位的话上一次填的任务名、
选的 PDF、勾的「自定义流程」、编过的流程图全都留在界面上——第二次
建任务等于接着上一次半途而废的表单继续填。

##### `quick_task(path: str) -> None`

「快速任务」（菜单 文件 → 快速任务）：拿一个 PDF **直接建任务**。

用户 2026-10-16：「导入PDF，直接创建任务」——省掉创建页那三步（选 PDF、
填名称、看/编流程）。

复用列表页那条**既有**链路（``start_create``：指纹 → 查重 → 建任务 →
进详情页），本方法只喂参数：

- **任务名 = PDF 文件名**（``Path(path).stem``，用户 2026-10-16：
  「快速任务，任务名称为PDF 文件名称默认」）。与创建页选完 PDF 后
  ``_autofill_name`` 自动填进去的那一份**完全一致**（那边也是取 stem，
  不带 ``.pdf``）；想改名去详情页页头的铅笔按钮。
- ``diagram=None`` ⇒ 用默认流程模板（字节拷贝）。

⚠️ 唯一"少做"的一步是**不经过创建任务页**；**查重那道闸仍会弹**——同一个
PDF 已经建过任务时再建第二个，多半是误操作，不该因为"快速"就跳过。

---

## `desktop.shell.feature_pages`

源码：[`desktop/shell/feature_pages.py`](../../desktop/shell/feature_pages.py)

独立功能入口页 / 设置页 / 切换数据目录。

### `class FeaturePagesMixin`

模块入口页、模块页与设置页的惰性构造和切换。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `modules_page() -> ModuleHubPage` | 「独立功能」入口页（惰性构造；外部截图/自测按这个方法取）。 |
| `show_modules() -> None` | 切到「独立功能」入口页（左侧导航那条「独立功能」走这里）。 |
| `show_module(key: str) -> None` | 切到某个模块页；首次进入时惰性构造。 |
| `module_page(key: str) -> QWidget \| None` | 已构造的模块页；**没建过返回 None**（自测用它断言"惰性没被破坏"）。 |
| `settings_page() -> SettingsPage` | 设置页（惰性构造；外部截图/自测按这个方法取）。 |
| `show_settings() -> None` | 切到设置页（左侧导航栏底部的「设置」条目走这里）。 |
| `rebind_store(store: TaskStore) -> None` | 把壳层与**已建页面**上的 store 引用一起换掉（换数据目录用）。 |

##### `show_module(key: str) -> None`

切到某个模块页；首次进入时惰性构造。

找不到该 key（注册表被改过、或旧导航项残留）时安静退回任务管理并提示，
不让壳层抛异常——导航项是用户能点的东西，任何输入都不该让程序崩。

##### `rebind_store(store: TaskStore) -> None`

把壳层与**已建页面**上的 store 引用一起换掉（换数据目录用）。

⚠️ 必须一起换：壳层自己持一份（惰性详情页构造时取的就是它）、列表页
持一份、已经建出来的详情页又持一份。只改 ``MainWindow.store`` 而漏掉
这里，惰性构造的详情页会继续指向**老目录**——表现是"打开的是同名任务
号的另一个任务"（`tests/selftests/task/last_stage.py` 就是这么红的：真实数据
目录里恰好也有 0001，而它停在拼版步）。测试的
「换 store 指向临时目录」这一手（`_context.prepare`）全靠它。

---

## `desktop.shell.navigation`

源码：[`desktop/shell/navigation.py`](../../desktop/shell/navigation.py)

壳层的导航交互：点击槽、主题、高亮同步、展开 / 收回。

### `class NavigationMixin`

导航条目点击、高亮与展开状态。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `current_route() -> str` | 当前**显示中**页面的路由键。 |
| `selected_route() -> str` | 导航栏**当前高亮**的条目路由键。 |
| `nav_is_expanded() -> bool` | 导航栏当前是否展开（``EXPAND``）。 |
| `toggle_nav() -> None` | 展开/收回导航栏（等价于点左上角的菜单按钮）。 |

##### `current_route() -> str`

当前**显示中**页面的路由键。

``QStackedWidget`` 里的页面对象与路由的映射在这里反查；模块页按
``_module_pages`` 的键匹配，任务列表/详情页按对象身份匹配。

##### `selected_route() -> str`

导航栏**当前高亮**的条目路由键。

⚠️ ``NavigationInterface`` 没有公开的"取当前项"接口（只有
``setCurrentItem``），所以这里自己记一份 ``_selected_route``——
高亮是我们在 :meth:`_sync_nav_to_page` 里设的，记它准确且无副作用。

##### `nav_is_expanded() -> bool`

导航栏当前是否展开（``EXPAND``）。

测试/截图脚本用它断言"默认是折叠的、点菜单按钮能展开"——qfluentwidgets
没有公开的 displayMode 读取接口，所以在这里封一层。

##### `toggle_nav() -> None`

展开/收回导航栏（等价于点左上角的菜单按钮）。

供菜单按钮之外的入口（自测、快捷键、将来的命令面板）复用同一条逻辑：
折叠时展开、展开时收回，**不改变**默认折叠这条约定。

⚠️ 必须走 ``NavigationInterface.toggle()``：``NavigationInterface``
**只有 ``expand()`` 没有 ``collapse()``**（收回在 ``panel`` 上），
自己拼 expand/collapse 会踩 ``AttributeError``。

---

## `desktop.shell.task_pages`

源码：[`desktop/shell/task_pages.py`](../../desktop/shell/task_pages.py)

任务列表 / 详情页的切换与预热。

### 模块常量

| 名称 | 值 |
| --- | --- |
| BUILD_IDLE_SECONDS | `1.0` |
| BUILD_RETRY_MS | `400` |
| DETAIL_PREWARM_TIMEOUT_S | `15.0` |

### `class DetailPrewarmer(QObject)`

详情页预热：**后台导入** + **空闲时构造**，主线程零长阻塞。

为什么拆两段（2026-11-29 用户「详情页预热也优化下」）
----------------------------------------------------
原来的预热是「启动 +3s 在主线程 ``import`` + ``构造``」，一次吃掉
**700~880ms** 的硬冻结（``QTimer`` 心跳实测），用户看到的就是"窗口出来了、
然后卡一下"。而这两件事的性子完全不同：

- **导入**（``desktop.pages.taskdetail`` 实测 400~700ms）：只解字节码、建类
  对象，**不碰任何控件**，放后台线程是安全的——实测导入期间主线程心跳最大
  停顿仅 ~60ms（GIL 每 5ms 让出一次，界面照常绘制），而放主线程时是一次
  **700ms 硬冻结**；
- **构造**（``TaskDetailPage`` 实测 300~320ms）：Qt 控件必须在主线程建，
  绕不过去。所以只挑**用户已停手 ≥1s 且无模态窗**的时刻做，一次会话做一次。

结果与"用户点进任务时才建"完全一致；预热只是抢在用户前面把那笔账付掉。
用户抢先点进任务时，``_ensure_detail_page`` 照旧当场建（此时模块已导入完，
只剩 260ms）——预热从不是必经路径。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(build_page, is_built, parent=None)` | :param build_page: 主线程回调，真正把页面建出来（含首面板）。 |
| `start() -> None` | 排一次预热（幂等：导入线程只起一次、构造只排一次）。 |
| `is_settled() -> bool` | 预热是否已有结论（页面建好，或导入失败放弃）。 |

##### `__init__(build_page, is_built, parent=None)`

:param build_page: 主线程回调，真正把页面建出来（含首面板）。
:param is_built: 无参回调，页面是否已经存在（用户可能抢先建了）。

##### `is_settled() -> bool`

预热是否已有结论（页面建好，或导入失败放弃）。

⚠️ **不包含**"还在等用户停手"这段：构造要等 1 秒无输入，这期间
队列会一直等它（正常只有一两秒）。等太久由队列的超时放行兜底。

### `class TaskPagesMixin`

任务列表页与惰性详情页的切换。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `show_tasks() -> None` | 切回任务列表页并刷新列表。 |
| `detail_page()` | 任务详情页（惰性构造）。 |
| `prewarm_detail_page() -> None` | 预构造详情页：**登记到后台队列**，由队列挑空闲档口跑。 |
| `detail_prewarm_done() -> bool` | 详情页预热是否已有结论（队列用它决定让不让位）。 |
| `open_detail(task_id: str) -> None` | 打开某个任务的详情页（行为与 ``app.py::_open_detail`` 一致）。 |
| `back_to_list() -> None` | 详情页「返回」→ 切回列表并刷新。 |

##### `show_tasks() -> None`

切回任务列表页并刷新列表。

⚠️ 不去手动 ``setCurrentItem``：切页会触发 ``pages.currentChanged``
→ :meth:`_sync_nav_to_page` 统一同步高亮，单点维护不易漏。

##### `detail_page()`

装饰器：`property`

任务详情页（惰性构造）。

保留这个名字：``tests/selftests/_context.py``
按 ``window.detail_page`` 取页面来操作控件（原来在 MainWindow 上，
现在壳层转发一层，外部契约不变）。

##### `prewarm_detail_page() -> None`

预构造详情页：**登记到后台队列**，由队列挑空闲档口跑。

用户点进任务之前，把"进页面要付的两笔钱"提前付掉：
① 模块导入（≈700ms，后台线程，主线程无感）；
② 页面构造 + 首面板（≈280ms，主线程，但只在用户停手 ≥1s 时做）。

⚠️ **为什么还要排个队**（用户 2026-11-29）：启动后同时有三件后台活
（详情页预热 / YOLO 预热 / 字体扫描），各排各的就会撞在一起抢 CPU 与
磁盘。现在统一走 ``desktop.services.background_tasks``，详情页预热排
第一，跑完才轮到 YOLO，最后才是字体扫描 —— 同一时刻只有一件在跑。

页面已经建好时只补一次首面板（幂等，20ms 级）——「刚导入完」那条
入口（``list_page.import_queued``）走的就是这条，这种补建没必排队。

##### `open_detail(task_id: str) -> None`

打开某个任务的详情页（行为与 ``app.py::_open_detail`` 一致）。

⚠️ 顺带把「PDF 渲染子进程池」**预热**一次（见
``pdf_render_service.prewarm``）：那套池首次建起来要 ~1.5s，不预热就
会砸在"用户看到的第一张缩略图"上。预热在后台线程做、幂等、不阻塞。

---

## `desktop.shell.widget`

源码：[`desktop/shell/widget.py`](../../desktop/shell/widget.py)

壳层根控件 ModuleShell（导航栏 + 页面栈）。

本文件只保留骨架（构造、收尾、按键转发），其余职责按功能分文件
（均位于 desktop/shell/）：

- navigation.NavigationMixin  导航点击槽 / 主题 / 高亮同步 / 展开收回
- task_pages.TaskPagesMixin   任务列表页与惰性详情页的切换、预热
- create_flow.CreateFlowMixin 创建任务页 / 快速任务 / 流程编辑页
- feature_pages.FeaturePagesMixin 独立功能入口页 / 模块页 / 设置页
- constants                   尺寸常量与路由键

（导航栏浅色背板 ``_NavBackdrop`` 与壳层同住本文件。）

### `class ModuleShell(TaskPagesMixin, CreateFlowMixin, FeaturePagesMixin, NavigationMixin, QWidget)`

壳层根控件：左侧导航 + 右侧页面栈。

对外暴露 :meth:`open_detail` / :meth:`back_to_list` 供 ``MainWindow``
转发（两者都走栈切换，行为与 ``app.py`` 原来的 ``_open_detail`` /
``_back_to_list`` 一致）。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(store: TaskStore, parent=None)` | 建导航与页面栈，挂上「任务管理」页，模块条目按注册表登记。 |
| `shutdown_workers() -> None` | 收尾所有页面的后台线程（壳层 + 惰性页 + 已建模块页）。 |
| `keyPressEvent(event) -> None` | ←/→ 在详情页内转发翻页（同 app.py 原逻辑，焦点链不消费时兜底）。 |

---

## `desktop.single_instance`

源码：[`desktop/single_instance.py`](../../desktop/single_instance.py)

desktop 单例守卫：**同一个构建**同时只允许一个 GUI 实例。

用户原则：开发版（源码 / hupper 启动）与正式版（安装的 gujitools.exe）是
两个不同的程序，**可以同时存在**——所以守卫按「构建身份」区分：

- 同一个构建第二次启动 → 检测到已有实例，把**那个**窗口带到前台、自己退出；
- 两个构建各跑各的，互不阻拦（即便它们共用同一个数据区）。

实现分两层：

- **互斥体**判定"是否已有本构建实例"：`CreateMutexW`，若 `GetLastError` 返回
  ERROR_ALREADY_EXISTS 则说明已有。句柄必须**存进模块级变量**——句柄被垃圾
  回收互斥体就销毁了，守卫随之失效（活到进程退出，正合需求）。
- **定向激活**（QLocalServer/QLocalSocket，按构建身份命名）：第二实例连上
  本构建专属的命名管道，请求"报出你的主窗口 HWND"，再由**自己**（刚被用户
  双击、握有前台权限的新进程）对该 HWND 做 ShowWindow/SetForegroundWindow。
  既有实例这边收到请求也会顺手 showNormal/raise/activateWindow 兜底。

⚠️ **绝不能按窗口标题找窗口**（旧行为 `FindWindowW(None, "古籍重製")`）：
开发版与正式版的窗口标题一模一样，两个窗口**同时开着**时再点一次图标，
按标题找会命中 Z 序里随便哪一个——把另一个构建的窗口带到前台、而自己退出，
用户看到的是"点 A 图标、弹出 B 窗口"。命名管道按构建身份命名（package_dir
的哈希），从机制上保证激活的永远是本构建自己的窗口。

⚠️ 仅 win32 有互斥体/前台 API；其它平台互斥体直接放行（本项目只在 Windows
打包发行），socket 激活通道跨平台可用。

### 模块常量

| 名称 | 值 |
| --- | --- |
| _MUTEX_PREFIX | `"Local\\GujiZhiZuo-Desktop-"` |
| _CHANNEL_PREFIX | `"GujiZhiZuo-Desktop-"` |
| _ERROR_ALREADY_EXISTS | `183` |
| _SW_RESTORE | `9` |
| _SW_SHOW | `5` |
| _CONNECT_TIMEOUT_MS | `1000` |

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `mutex_name(identity: str) -> str` | 由构建身份推出互斥体名。 |
| `channel_name(identity: str) -> str` | 激活通道（QLocalServer）名，与互斥体同一套身份哈希、前缀不同。 |
| `release() -> None` | 主动放掉单例互斥体与激活通道（**离开程序前**给"重启"让位）。 |
| `acquire(identity: str) -> bool` | 尝试持有本构建的单例互斥体。False = 已有本构建实例（调用方应退出）。 |
| `try_activate_existing(identity: str) -> bool` | 已有本构建实例在监听 → 让它报出主窗口 HWND，并把**那个**窗口带到前台。 |
| `start_activation_server(identity: str, window_provider) -> bool` | 为本构建架起激活通道。第二实例连上来时报出主窗口 HWND。 |

#### `mutex_name(identity: str) -> str`

由构建身份推出互斥体名。

identity 用 **desktop 包目录**（`desktop.utils.files.package_dir()`）：
源码是 `D:\...\desktop`，打包是 `...\guji\_internal\desktop`——同一构建
稳定不变，两个构建互不相同。

#### `release() -> None`

主动放掉单例互斥体与激活通道（**离开程序前**给"重启"让位）。

``acquire`` 的句柄本来靠进程退出才释放；设置页「立即重启」会先起一个
新进程再关自己，新进程若在旧进程退出前启动就会被互斥体挡住。这里提前
``CloseHandle`` 并关掉监听，两边就能顺利交接。

⚠️ 只用于**同一构建的主动重启**；不要放进正常退出路径——正常退出由
进程结束自然释放，提前释放会让"退出瞬间再点图标"多开一个窗口。

#### `try_activate_existing(identity: str) -> bool`

已有本构建实例在监听 → 让它报出主窗口 HWND，并把**那个**窗口带到前台。

返回 False = 没连上（没有实例，或它的通道没架起来）；调用方无论如何都
应该退出——互斥体已经判过"本构建只能有一个实例"。

⚠️ 客户端用**信号驱动 + 嵌套 QEventLoop**，不要用 ``waitFor*`` 阻塞式：
实测（2026-10-13 offscreen 探针）"工作线程里 waitFor*"形态下，客户端
报告已写出、服务端却一个字节都收不到、readyRead 永不触发；纯事件循环
形态全链路通。第二实例走到这里时 QApplication 已建好、exec() 还没跑，
嵌套 loop 正好把双方事件都转起来。
⚠️ 前台调用由**本进程**做：它是刚被用户双击启动的进程，握有 Windows 的
前台设置权限；既有实例在后台调 SetForegroundWindow 通常会被系统拦下
（只闪任务栏）。

#### `start_activation_server(identity: str, window_provider) -> bool`

为本构建架起激活通道。第二实例连上来时报出主窗口 HWND。

``window_provider`` 是惰性取窗口的回调（启动期通道要先于主窗口架起来，
占住"第一个实例"的位置；等第二实例真连上来时窗口早已建好）。回 None
时只回 "0"，客户端不去动前台。

返回 False = 监听失败（极少见；此时第二实例只能安静退出，无伤大雅）。

---

## `desktop.stages.detect_stage`

源码：[`desktop/stages/detect_stage.py`](../../desktop/stages/detect_stage.py)

detect 阶段执行器：单图检测 + 批量检测。

重依赖（torch/ultralytics）由**常驻 YOLO 服务**承担（见
`functions/yolo_service.py`）：本进程只发「图片路径」过去等结果，因此一个
worker 起来只需几百毫秒，模型全局只加载一次、多次检测共用。

日志按用户要求逐张留痕——「模型加载用时」+「每张 detect 了哪个文件、结果
如何、花了多久」+「总计用时」。没有这些，一次检测跑完日志里只有进度条在动，
用户根本不知道到底执行了什么。

### 模块常量

| 名称 | 值 |
| --- | --- |
| SUBMIT_JPEG_QUALITY | `95` |

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `run_detect(config: dict) -> int` | 检测单张图片的内容框（半幅左右 / 整幅），返回像素坐标（重依赖由常驻服务承担）。 |
| `run_detect_pages(files: list[Path], *, workers: int, report) -> dict` | 逐页检测（**全仓唯一实现**）：子进程阶段与 singletask 执行器都调这里。 |
| `run_detect_stage(config: dict) -> int` | detect 阶段：逐图检测内容框（半幅左右 / 整幅）并上报坐标，不切割、不生成任何文件。 |
| `run_detect_submit_stage(config: dict) -> int` | detect 提交：把**每个检测框**裁成一张图，写入 ``stages/detect``（JPG q95）。 |

#### `run_detect_pages(files: list[Path], *, workers: int, report) -> dict`

逐页检测（**全仓唯一实现**）：子进程阶段与 singletask 执行器都调这里。

**每次执行都重新跑全部页**（用户 2026-10-26：不再复用上次结果）。

参数:
    files: 全部待处理的图片（按页序）。
    workers: 并发线程数；<=0 时按 ``core.args.default_workers`` 自动取。
    report: ``(事件名, 负载)`` 回调，名字取 ``log`` / ``progress`` /
        ``page_boxes``（与 ``desktop.steps.kernel.Report`` 同形）。

返回:
    统计字典：``done/left/right/full/failed/cost/elapsed/
    load_seconds/workers``。

⚠️ 为什么抽出来（用户 2026-10-20 的第二个问题）：singletask 与任务流程
必须跑**完全相同**的检测循环（并发、逐页日志、槽位事件），各写一份必然
漂移；这里只负责"怎么跑"，不关心产物落到哪个文件。

#### `run_detect_stage(config: dict) -> int`

detect 阶段：逐图检测内容框（半幅左右 / 整幅）并上报坐标，不切割、不生成任何文件。

检测算法复用 `functions.detect.detect_page_boxes_by_path`（内部即 CLI crop /
cropremove 用的同一入口），最终裁剪框由 GUI 按同一套规则
（`utils.box_geometry.compute_final_boxes`）从检测框实时推导，用于预览标注。

⚠️ 2026-10-22：本函数**只出框**。检测出几个框就裁几张图是
:func:`run_detect_submit_stage`（「提交本次任务」）的事——第二步界面上
就是「检测 → 提交」两步语义。

⚠️ 逐页循环本体在 :func:`run_detect_pages`（与 singletask 共用一份）；本函数
只负责 stdout 拦截、任务上下文与事件协议（``{"type": name, **context, **payload}``）。

#### `run_detect_submit_stage(config: dict) -> int`

detect 提交：把**每个检测框**裁成一张图，写入 ``stages/detect``（JPG q95）。

用户 2026-10-22 口径：

> 检测版框流程，提交时把检测到的版框里面的内容裁剪出来。
> 提交任务，本步骤才算是执行完毕，才能转入下一阶段。

也就是说这一步是"CLI crop 的两步版"：检测出一组框（人工可改）→
提交时真正按框裁图。**没提交 = 没产物**，下一步（去底色）的输入
目录是空的，自然转不过去。

几何/命名/张数（``plan_detect_submit_entries`` → ``entry_to_effect_spec``
→ ``plan_submit_job`` → ``compose_region_output``）：检测出几个框就裁几张
图，``-l`` / ``-r`` 命名、单栏书归一化、用户指定左右这些既有约定不变。

产物格式为 **JPEG q95（4:4:4）**：裁图只作为下一步去底色的输入，不需要
无损；q95 在扫描件上与源像素 PSNR≈47.8dB，二值化后差异 ≤0.1%，体积
约为旧 PNG 的 1/3、编码耗时约为 1/14（见 docs/dev/webp-format-benchmark.md
的 3.2.1）。旧版本同页的 ``.png`` 会在写成功后删掉，避免下游把同一页
的两个后缀当成两页。

args["_effects"] = [
    {"file": 源页图, "label": 输出文件名(无扩展名),
     "effect": {"boxes": [[x1,y1,x2,y2]], "border": "0"}},
    …
]

---

## `desktop.stages.events`

源码：[`desktop/stages/events.py`](../../desktop/stages/events.py)

worker 子进程的事件输出层。

分两层职责，**顺序很重要**：

1. **结构化通道**（主）：`JsonLinesReporter` 实现 `core.reporter.Reporter` 协议，
   由阶段执行器注入给功能模块。进度、检测框、页尺寸等「给程序读的信号」直接
   以字典形式写成 JSON Lines，不经过任何字符串解析 —— 改文案不会再静默打断
   GUI 进度条。
2. **兜底通道**（辅）：`ProgressStream` 拦截功能模块（以及第三方库）的 print，
   把**人读日志**转发为 ``{"type": "log"}`` 事件。它不再做正则解析。

历史包袱说明：以前没有结构化通道，所有信号都靠 ProgressStream 跑正则从中文
提示里捞（`进度: d/t`、`图片总数: n`、`[boxes] …`、`[imgsize] …`）。那种
「文案即契约」的耦合已移除；`[boxes]`/`[imgsize]` 两行文本仍在 functions 侧
兼容保留一个版本，便于对照验证，但本文件不再解析它们。

### `class JsonLinesReporter`

把功能模块的结构化汇报写成 JSON Lines（worker → GUI 的正式协议）。

context 提供 task_id/stage/run_id，附加到每条事件上供 GUI 归位到具体任务。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(context: dict, stream=None)` | — |
| `progress(done: int, total: int) -> None` | — |
| `event(name: str, **payload: Any) -> None` | 转发具名事件。 |
| `log(message: str) -> None` | — |

##### `event(name: str, **payload: Any) -> None`

转发具名事件。

`progress_total`（引擎先给出总数、尚无完成量）在协议上仍是一条
progress 事件：GUI 只关心 total 用来设进度条 range，因此这里
统一映射为 done=0 的 progress，避免新增一种 GUI 不认识的事件类型。

⚠️ 这条规则与 :class:`core.reporter.CallbackReporter`（进程内那条路）
**必须同时存在且一致**——两处曾分叉过一次，导致独立功能页永远拿不到
上限。判定用的是同一个常量 :data:`~core.reporter.PROGRESS_TOTAL_EVENT`。

### `class ProgressStream(io.TextIOBase)`

拦截功能模块的 print 输出，原样转发为人读日志事件。

⚠️ 这里**刻意不做任何解析**。以前它跑四条正则从中文提示里捞进度与结构化
数据，属于「文案即契约」——改一句提示就静默断掉 GUI 进度条。现在信号走
`JsonLinesReporter`，本类只负责让日志视图不漏行（含第三方库的 print）。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(real_stdout, context: dict)` | real_stdout 为真实输出流；context 提供 task_id/stage/run_id，会附加到 |
| `writable() -> bool` | 恒为 True：本流始终接受写入。 |
| `write(text: str) -> int` | 按换行或回车切分输出边界，逐行转发日志；返回写入字符数（满足 io.TextIOBase 约定）。 |
| `flush() -> None` | 空实现（行缓冲已在 write 中处理，无需真正刷盘）。 |

##### `__init__(real_stdout, context: dict)`

real_stdout 为真实输出流；context 提供 task_id/stage/run_id，会附加到
本流发出的每条事件上，供 GUI 归位到具体任务与阶段。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `emit(payload: dict, stream=None) -> None` | 向 GUI 输出一条 JSON Lines 事件（线程安全）。 |

#### `emit(payload: dict, stream=None) -> None`

向 GUI 输出一条 JSON Lines 事件（线程安全）。

stream 缺省写真实 stdout；窗口化打包运行时 sys.stdout 可能为 None，
此时由 _real_stdout() 兜底到文件描述符 1。

⚠️ 序列化与写入必须在同一把锁里：先序列化再抢锁会让两个线程的
payload 交替入队、输出的仍是交错行。

---

## `desktop.stages.generic_stage`

源码：[`desktop/stages/generic_stage.py`](../../desktop/stages/generic_stage.py)

通用阶段执行器：CLI 功能阶段（run_stage）+ PDF 渲染阶段（run_extract_stage）。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `run_stage(config: dict) -> int` | 在子进程中执行一个 CLI 功能阶段，返回进程退出码（0/130/1）。 |
| `run_extract_stage(config: dict) -> int` | extract 阶段：直接把源文件（PDF/DjVu）提取到任务目录 stages/extract/（无嵌套布局）。 |

#### `run_stage(config: dict) -> int`

在子进程中执行一个 CLI 功能阶段，返回进程退出码（0/130/1）。

config 需含 task_id/stage/run_id/args。结构与人类日志走两条通道：

- **结构化**：`JsonLinesReporter` 注入给功能模块，进度 / 检测框 / 页尺寸
  直接以字典写成 JSON Lines（不再靠正则解析中文提示）；
- **人读日志**：ProgressStream 仍拦截 stdout 转发为 log 事件，保证日志
  视图一行不漏（含第三方库的输出）。

通过 args['_outpath'] 可覆盖功能模块计算出的输出目录。异常以 error 事件
回报，不抛到上层。

#### `run_extract_stage(config: dict) -> int`

extract 阶段：直接把源文件（PDF/DjVu）提取到任务目录 stages/extract/（无嵌套布局）。

复用 utils.pdf_extract.render_pages_parallel 的提取/并发实现（与 CLI 同一份），
但不走 CLI 的 <out_root>/<源文件名>/images 输出规则。

⚠️ 这里曾经直接调 process_page_batch(全部页码) —— 那是**串行**的，
GUI 提取因此比 CLI 慢数倍。并发逻辑在 render_pages_parallel 里。

---

## `desktop.stages.print_stage`

源码：[`desktop/stages/print_stage.py`](../../desktop/stages/print_stage.py)

print 阶段执行器：成品图**直通** + 需要区域拼接的效果图落暂存，再生成 PDF。

页序完全由 ``args["files"]``（GUI 第四步列表顺序）决定，不依赖文件名
排序。取图（``_effects``）绝大多数是**上一步已落地的成品实体文件**
（拼版产物 / 「提交本次任务」产物，2026-10-12 用户口径：第四步只做
"上纸"排版，不重拼版）——这些条目原路径直通给 PDF 生成，不做任何
解码/转码；只有带区域合成规格的条目才经一次性暂存目录物化。

### 模块常量

| 名称 | 值 |
| --- | --- |
| _STAGING_ROOT_NAME | `"guji-print-staging"` |
| _OWNER_FILE | `"owner.pid"` |

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `staging_root() -> Path` | 所有效果图暂存目录的固定根。 |
| `sweep_orphan_staging(exclude: Path \| None=None) -> int` | 删掉「属主进程已死」的暂存目录，返回删除个数。 |
| `run_print_stage(config: dict) -> int` | print 阶段：需要区域拼接的效果图合成落暂存，其余成品图**直通**，再生成 PDF。 |

#### `sweep_orphan_staging(exclude: Path | None=None) -> int`

删掉「属主进程已死」的暂存目录，返回删除个数。

`exclude` 传自己正在用的目录（绝不删自己）。

#### `run_print_stage(config: dict) -> int`

print 阶段：需要区域拼接的效果图合成落暂存，其余成品图**直通**，再生成 PDF。

效果合成放在子进程而非 GUI 线程：既不阻塞界面，也避免 GUI 侧
QProcess 从回调链启动时 Windows 下通知丢失的问题。

args["_effects"] = [
    {"file": 源图路径, "label": 输出条目名,
     "effect": {"boxes": [[x1,y1,x2,y2]], "border": str|None}},
    …
]

⚠️ **成品直通**（2026-10-12 用户口径）：拼版 /「提交本次任务」的产物在
**上一步就已经落成实体文件**，第四步只做"上纸"排版（纸张/边距/标题/
页码）——预览与 PDF 都不重拼版。因此 ``effect`` 为空的条目把**原路径**
直接交给 PDF 生成，不再整图 QImage 解码 + PNG 重编码写暂存：几百页的
书原本要白做两轮全分辨率编解码，"合成效果图"阶段也因此几乎瞬间完成。
暂存目录只在真有区域合成条目时才创建（懒创建）。

页序完全由 ``args["files"]`` 这份**有序清单**决定——CLI 侧不读目录、
不解析文件名，页序与第四步列表严格一致（拖拽重排无需任何物理文件改动）。

---

## `desktop.stages.rembg_stage`

源码：[`desktop/stages/rembg_stage.py`](../../desktop/stages/rembg_stage.py)

rembg 阶段执行器：**一步**完成整图去底色并直接落成品图。

用户 2026-10-22 口径：

> 「生成预览」改成「执行去底色」，直接去底色到 rembg，不再需要预览了，
> 图片直接全局 otsu……输入什么图片尺寸，输出就什么图片尺寸。

所以这里**只有一个动作**：读输入图 → ``utils.rembg_page``（所选阈值算法，
默认全局 Otsu）→ 白底转透明的 PNG 写进 ``stages/rembg[~节点]``。没有预览目录、
没有提交动作，也不按检测框裁剪（裁剪已在第二步「提交本次任务」完成）。

用户 2026-12-01 口径——**取样倍数**（面板「预处理 → 取样倍数」，下拉只有
1/2/3/4 四档）：默认不勾选 = 按 1 倍取样（历史行为）；勾选后默认 2 倍——
整页先按 N 倍插值放大再做阈值判定、出口缩回原尺寸（``sampling``，产物仍是
输入尺寸）。倍数越大抗锯齿能力越强、速度越慢、产物体积越大。是否取样完全
由面板参数（``sample`` 键）决定，实时预览走同一份。

每页实际使用的算法会写进任务根目录的 ``rembg_methods[~节点].json``
（``{页名: 算法 key}``），供事后核对"这张图是按哪种方法去底色的"。

产物一律是**白底透明**的 PNG（规则与编码形态的唯一实现在
``utils/transparent_png.py``）：第四步 PDF 排版依赖透明底叠在纸上。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `run_rembg_stage(config: dict) -> int` | 整图去底色：输入目录里的每张图 → ``stages/rembg[~节点]/<同页名>.png``。 |

#### `run_rembg_stage(config: dict) -> int`

整图去底色：输入目录里的每张图 → ``stages/rembg[~节点]/<同页名>.png``。

args 约定：

- ``input``：输入图片目录（或单张图片）；
- ``_outpath``：精确输出目录（调用方给节点作用域后的 ``stages/rembg``）；
- ``clean``：开始前清空输出目录；
- ``algorithm/window/k``：去底色算法与局部参数（``algorithm`` = 全量默认值）；
- ``algorithms``：逐张算法覆盖表 ``{页名: 算法 key}``（用户单独调过的页）；
- ``offset/type/seal/sealcolor/sealarea/sealmin_sat``：其他去底色参数。

``page_done`` 事件带 ``source``（输入图）与 ``output``（成品图），GUI 据此
边跑边把该页刷成去底色结果。

---

## `desktop.steps.aggregate`

源码：[`desktop/steps/aggregate.py`](../../desktop/steps/aggregate.py)

**聚合任务**的流程派生（纯逻辑，无 Qt——store 与自测都能导入）。

## 聚合任务是什么

同一部书拆成多个 PDF 子集、各建一个普通任务分别处理；处理到某一步（比如
「图片拼版」）之后，想把**所有子任务在这一步的产物**合并成一本完整的 PDF。
聚合任务就是这样一条任务：它的输入不是源文件，而是**若干成员任务在同一
节点上的产物**。

- 成员任务：创建聚合任务时从已有任务里挑选（弹窗多选），**顺序有意义**
  （决定合并时的页序）；
- 起始节点：**全体成员共用一个**（用户 2026-11-17 本轮口径：界面上用
  checkbox 列表**单选**一个），候选 = 所选子任务里**任意一个已经完成**的阶段
  （:func:`any_member_stages`，并集，用户 2026-11-18 口径；早先是"每个成员
  流程图里都有"的交集）。候选**跟着子任务列表变**：一个子任务都没选时不是
  空清单，而是允许的全集。聚合流程从起始节点开始派生：**前面的丢弃，后面的
  接上**；
- 起始节点**可以是「提取图片」**（``extract``，用户 2026-11-18：「可选，但是
  提取只能使用其产生的结果，没有输入源」）——这种聚合任务的输入就是各成员
  的提取产物（:mod:`desktop.services.aggregate_ingest` 只搬产出、不搬输入）。

⚠️ 并集有个必须让用户看见的代价：某成员没跑到这个节点 ⇒ 它交不出这一步的
产物，汇集时它的页面会被跳过。所以界面要在候选下方点名**缺这个节点的子任务**
（:func:`missing_members`），别让"少了一册"悄悄发生。

⚠️ **产物怎么进来**（本模块只管"流程从哪开始"，不管文件搬运）：创建之后由
:mod:`desktop.services.aggregate_ingest` 在后台把各成员在起始节点上的
**输入**（落到 ``stages/input/<NNN>_<页名>``）与**产出**（落到同一步骤的
产物目录）按成员顺序复制进来，并把起点记成"已完成"。统一模型（用户
2026-11-18 晚）：**x 的输入做聚合起点的输入，x 的输出做聚合起点的输出**。
两个例外：``extract`` 起点不搬输入（成员的源 PDF 不搬）；``print`` 起点
不搬产出也**不记已完成**——它的输出是聚合任务现场执行生成的 PDF。
页名前缀保证成员顺序与页序都不丢。

## 流程怎么派生

真源仍是默认模板 ``task_default.bpmn``（不在这里写第二份流程顺序）：
从模板的**拓扑序**里找到起始节点，把它之前（拓扑序在前）的可执行节点
全部丢掉，然后：

- 换一个新开始事件「聚合输入」（原「上传文件」对聚合任务语义不对——
  聚合任务没有源文件）；
- 起始节点是 ``imposition`` / ``print`` 时把「是否拼版」网关一起丢掉：
  网关守护的是"拼版做不做"，用户明确选了从拼版开始（或拼版已被丢弃），
  "否"分支与选择自相矛盾；
- 结束事件（生成PDF）挂在 print 后面，print 恒被保留 ⇒ 恒保留；
- 保留图上其余节点间的连线与标签（网关的「是/否」）、以及挂在**保留**
  节点上的文字注释；
- 最后 :meth:`FlowDiagram.relayout` 重排坐标（被丢弃节点留下的空洞
  不能留在图上）。

派生出来的图交给创建面板的编辑器展示/微调；用户没再编辑时 store 直接
落这张派生图（聚合任务的 ``flow.bpmn`` **永远不是**默认模板的字节拷贝
——默认模板里还有 extract，语义不对）。

### 模块常量

| 名称 | 值 |
| --- | --- |
| AGGREGATE_START_LABEL | `"聚合输入"` |

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `aggregate_start_label(stage: str) -> str` | 起始节点的**中文**名（勾选框/摘要文案用；唯一走 ``stage_label``）。 |
| `earliest_aggregate_stage(stages) -> str` | 成员节点清单里**拓扑序最早**的一个。 |
| `any_member_stages(stage_lists) -> tuple[str, ...]` | 候选起始节点 = **任意一个**成员已经完成的阶段（并集，按拓扑序）。 |
| `missing_members(stage: str, stage_lists) -> tuple[int, ...]` | 哪些成员**没完成** ``stage``（返回它们在 ``stage_lists`` 里的下标）。 |
| `preferred_start_stage(stage_lists, current: str='') -> str` | 成员变了、当前起点不在候选里时，**默认落到哪个节点**。 |
| `derive_aggregate_diagram(start_stage: str) -> FlowDiagram` | 从默认模板派生聚合任务的流程图：**从 ``start_stage`` 开始，前面丢弃**。 |

#### `earliest_aggregate_stage(stages) -> str`

成员节点清单里**拓扑序最早**的一个。

⚠️ 界面本轮改回**全体共用**一个起始节点（用户 2026-11-17 本轮），这个
函数现在只服务 store 的 ``member_stage`` 归一（老口径的 ``member_stages``
仍可能长短不一，落库时取最早的那个）。

清单为空、或给进来的全不在 :data:`AGGREGATE_START_STAGES` 里 ⇒ 返回
**空串**（调用方自己兜底），这里不猜。

#### `any_member_stages(stage_lists) -> tuple[str, ...]`

候选起始节点 = **任意一个**成员已经完成的阶段（并集，按拓扑序）。

用户 2026-11-18：起始节点清单**跟着所选子任务变**——"现有任务已经存在
生效的节点是提取、检测、去底，因此可以选择这些节点中的一个"。早先的
交集口径（每个成员流程图里都必须有）在"各子集跑到不同步"时会收成空集
（实测：三个子任务分别完成 检测/检测/去底 ⇒ 交集只剩提取），用户看不
到任何可变项，只能看到兜底的全集——那正是这条反馈要治的病。

⚠️ 并集的代价：没跑到这个节点的成员交不出产物，汇集时会缺它的页面。
调用方必须用 :func:`missing_members` 点名叫出这些成员，别静默少册。

``stage_lists`` = 逐成员**已完成**的阶段（各自
``store.completed_aggregate_stages``）。空输入（还没选子任务）⇒
**空元组**，由调用方决定怎么兜底（创建面板按允许的全集先列出来），
这里不猜。

#### `missing_members(stage: str, stage_lists) -> tuple[int, ...]`

哪些成员**没完成** ``stage``（返回它们在 ``stage_lists`` 里的下标）。

界面拿它点名"选了这个节点，但这几册没跑过 ⇒ 汇集时不会带上它们的页面"。
没选成员时返**空元组**（没有"成员缺"这回事，别报假警）。

#### `preferred_start_stage(stage_lists, current: str='') -> str`

成员变了、当前起点不在候选里时，**默认落到哪个节点**。

规则（按优先级）：

1. ``current`` 还在候选里 ⇒ 原样保留（用户已经选过就别动他）；
2. 有**每个成员都完成**过的节点 ⇒ 取其中**最靠后**的那个：那是"各子集
   都已做到、直接合并就能出书"的位置，既不丢页、也不重跑；
3. 一个公共节点都没有（有人啥都没跑）⇒ 退回并集里**最靠前**的那个：
   起点越早，能交得出产物的成员越多——宁可多跑几步，也不静默少册。
   缺页风险由界面的点名提示兜住。

空输入（没选成员）⇒ 返回 ``current``，让调用方自己兜底。

#### `derive_aggregate_diagram(start_stage: str) -> FlowDiagram`

从默认模板派生聚合任务的流程图：**从 ``start_stage`` 开始，前面丢弃**。

- ``start_stage`` 不在 :data:`AGGREGATE_START_STAGES` 里、或模板读不到
  ⇒ 返回**空图**（调用方按"没有流程"处理，不抛异常——与
  :func:`load_default_diagram` 同一条纪律）；
- 返回的图已 :meth:`FlowDiagram.relayout` 重排坐标，可直接 ``save()``。

---

## `desktop.steps.bpmn_diagram.constants`

源码：[`desktop/steps/bpmn_diagram/constants.py`](../../desktop/steps/bpmn_diagram/constants.py)

BPMN 模型的常量：命名空间、元素类型、默认尺寸、排版容差、节点别名。

### 模块常量

| 名称 | 值 |
| --- | --- |
| BPMN_NS | `"http://www.omg.org/spec/BPMN/20100524/MODEL"` |
| BPMNDI_NS | `"http://www.omg.org/spec/BPMN/20100524/DI"` |
| DC_NS | `"http://www.omg.org/spec/DD/20100524/DC"` |
| DI_NS | `"http://www.omg.org/spec/DD/20100524/DI"` |
| GUJI_NS | `"https://guji.tools/bpmn/2025"` |
| KIND_START | `"startEvent"` |
| KIND_END | `"endEvent"` |
| KIND_TASK | `"task"` |
| KIND_EXCLUSIVE | `"exclusiveGateway"` |
| KIND_PARALLEL | `"parallelGateway"` |
| KIND_INCLUSIVE | `"inclusiveGateway"` |
| KIND_INTERMEDIATE | `"intermediateCatchEvent"` |
| AUTO_GAP_X | `60.0` |
| AUTO_GAP_Y | `150.0` |
| AUTO_PADDING | `24.0` |
| LAYOUT_GAP_X | `80.0` |
| LAYOUT_GAP_Y | `56.0` |
| LAYOUT_NOTE_GAP | `30.0` |
| LAYOUT_NOTE_STEP | `12.0` |
| ROUTE_ALIGN_TOLERANCE | `8.0` |
| CORNER_CELL_EPS | `12.0` |
| NOTE_CHAR_W | `13.0` |
| NOTE_LINE_H | `16.0` |
| NOTE_CHROME_W | `26.0` |
| NOTE_MIN_H | `30.0` |

---

## `desktop.steps.bpmn_diagram.diagram`

源码：[`desktop/steps/bpmn_diagram/diagram.py`](../../desktop/steps/bpmn_diagram/diagram.py)

``FlowDiagram`` 本体：字段定义 + 各职责 mixin 的组合。

### `class FlowDiagram(_QueryMixin, _SlotMixin, _LayoutMixin, _SerializationMixin, _RoutingMixin)`

一张完整的流程图：节点 + 连线 + 坐标（= bpmn 文件的全部内容）。

``boxes`` / ``waypoints`` 直接来自文件的 **DI 段**（``dc:Bounds`` /
``di:waypoint``）——这正是 bpmn.io 等编辑器存布局的地方，所以"页面上看到
的"与"文件里存下的"是同一份坐标。文件没有 DI 段时按 :meth:`auto_layout`
兜底排一份。

---

## `desktop.steps.bpmn_diagram.elements`

源码：[`desktop/steps/bpmn_diagram/elements.py`](../../desktop/steps/bpmn_diagram/elements.py)

图的元素数据模型：节点 / 连线 / 注释。

### `class DiagramNode`

流程图上的一个**节点**（图形意义上的，不是运行阶段）。

``kind`` 是 BPMN 元素类型（:data:`KIND_TASK` 等）；``stage`` 是它对应的
运行阶段 key（接不上就是 ``None``，照样画）。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `is_gateway() -> bool` | — |
| `is_event() -> bool` | — |

### `class DiagramFlow`

一条**连线**（BPMN ``sequenceFlow``）。

``label`` 是边上写的字（如网关分支的「否」）。它**只是显示文案**——
运行语义由状态机管，这里不解释它。

### `class DiagramNote`

节点旁边的一条**文字注释**（BPMN ``textAnnotation`` + ``association``）。

用户在 bpmn.io 里给节点挂的说明（例如「图片拼版」→「古籍图片拼版」）。
它**不参与运行**，但必须**显示出来**——那是作者写在图上的话，丢了等于
把图的信息删了一半。

:attr:`attached_to` 是它挂在哪张节点上（``association`` 的 ``sourceRef``）；
空串表示没挂（图上孤立的一条注释）。

---

## `desktop.steps.bpmn_diagram.helpers`

源码：[`desktop/steps/bpmn_diagram/helpers.py`](../../desktop/steps/bpmn_diagram/helpers.py)

纯函数助手：XML 标签、节点名 → 阶段、注释尺寸、默认尺寸。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `stage_of_name(name: str, guji_stage: str \| None=None) -> str \| None` | 节点名（或扩展属性）→ 运行阶段 key；认不出返回 ``None``。 |
| `default_size(kind: str) -> tuple[float, float]` | 某类元素的默认宽高（文件缺 DI 段时用）。 |

#### `stage_of_name(name: str, guji_stage: str | None=None) -> str | None`

节点名（或扩展属性）→ 运行阶段 key；认不出返回 ``None``。

⚠️ **认不出不报错**：用户可能在图上画了本工具没有的节点（备注、其他
系统步骤）。那些节点该照常显示，只是不参与运行——报错会让整张图打不开。

---

## `desktop.steps.control`

源码：[`desktop/steps/control.py`](../../desktop/steps/control.py)

共用步骤控制组件：把「选源 → 调参数 → 执行/中断」这条链装成一块控件。

这一块就是三个模块页右栏的**全部内容**：一块**大输入区**（拖文件/拖文件夹/
点选，见 :class:`~desktop.steps.source_zone.SourceZone`）、一个输出目录按钮、
一个参数面板（来自 :class:`StepSpec`）、执行与中断按钮。
三个模块各持**自己的一份实例**（各自的 :class:`StepKernel`、各自的源/输出），
因此**互不影响**——没有共享的可变状态，一个模块在跑不会让另一个模块的按钮变灰。

对外 API 与用户口径一一对应（"入口文件目录，输出文件目录"）：

- :meth:`source` / :meth:`set_source` —— 入口（文件或目录）；
- :meth:`output` / :meth:`set_output` —— 出口目录；
- :meth:`args` —— 参数面板收集到的参数；
- :meth:`run` / :meth:`cancel` / :meth:`busy` / :meth:`shutdown`。

「用户给的路径 → 一个源」的归一化**不在这里**：它住在
:meth:`desktop.steps.spec.StepSpec.resolve_source`（纯逻辑、可单测），
本类只负责把结果画出来并发出 ``source_changed``。

⚠️ 本组件**只发信号、不弹 InfoBar**：提示语由宿主页面（模块页有页头状态行与
日志区）决定怎么呈现。这样同一块控件既能放进模块页，也能放进将来的批处理界面。

### `class StepControl(QWidget)`

一个步骤的控制区（无卡片外壳，宿主自己包 :class:`Card`）。

信号：

- ``status(text, kind)``：状态文案 + 语义（info/success/warning/error）；
- ``progress(done, total)``：执行进度（``total=0`` 表示未知）。
  ⚠️ 本组件**自己**也消费它来驱动 ``progress_row``，信号照常往外发——
  宿主页面要另做呈现（例如拼图页有两条执行线）时仍接得到；
- ``finished(output)``：成功，参数是输出目录；
- ``failed(message)``：失败原因；
- ``log(text)``：一行人读日志；
- ``source_changed(path)``：源变了（宿主可据此更新副标题/预览）；
- ``running_changed(bool)``：开始/结束执行（宿主可据此禁用别的入口）；
- ``event(name, payload)``：步骤私有的结构化事件（如 ``page_boxes``），
  给"产物不是文件"的步骤用（detect 报框坐标）。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(spec: StepSpec, job=None, zone: SourceZone \| None=None, parent=None)` | 按 ``spec`` 组装控件；``job`` 省略时按 ``spec.command`` 造命令 job。 |
| `add_extra(widget: QWidget) -> None` | 把宿主特有的控件插到「参数面板之后、弹性空白之前」。 |
| `set_run_visible(visible: bool) -> None` | 显隐「执行」主按钮（中断按钮不动）。 |
| `source() -> Path \| None` | 当前源（文件或目录）；未选为 ``None``。 |
| `set_source(path: Path \| str \| None) -> None` | 设置源；未手动选过输出时，按 :meth:`StepSpec.default_output` 重推输出。 |
| `output() -> Path \| None` | 当前输出目录；未定则为 ``None``（执行时按默认规则补）。 |
| `set_output(path: Path \| str \| None) -> None` | 显式设置输出目录（会被记为"手动选择"，不再自动覆盖）。 |
| `args() -> dict` | 参数面板收集到的参数（面板为 ``None`` 时是空字典）。 |
| `zone_detail(source: Path \| None=None) -> str` | 大输入区第二行的说明文案（宿主想知道"显示里写了什么"时用）。 |
| `run() -> None` | 校验前置条件并起后台执行。校验不通过只发 ``status``，不弹窗。 |
| `cancel() -> None` | 请求中止当前执行。 |
| `busy() -> bool` | 是否正在执行。 |
| `shutdown(timeout_ms: int=1500) -> None` | 收尾执行线程（页面关闭时必须调）。 |

##### `__init__(spec: StepSpec, job=None, zone: SourceZone | None=None, parent=None)`

按 ``spec`` 组装控件；``job`` 省略时按 ``spec.command`` 造命令 job。

``zone``：宿主已经建好的**大输入区**。模块页把它横跨整幅放在页头下方
（用户要的"页面上有一个大的输入框"），这时候传进来，本组件只接线、
不重复摆放；不传就自己建一个摆在自己顶部（给"整块塞进卡片"的用法）。

##### `add_extra(widget: QWidget) -> None`

把宿主特有的控件插到「参数面板之后、弹性空白之前」。

为什么需要：模块页会在共用控制区里加自己的段（检测页的「导出」块、
导出进度）。直接 ``layout().addWidget`` 会排到执行/中断按钮**下面**，
主按钮就被挤到右栏中间了（用户 2026-11-17：「输出目录/执行/中断等，
放在控制面板底部」）。统一走本方法，宿主加的东西跟着参数面板走，
弹性空白与底部动作区的位置永远不变。

##### `set_run_visible(visible: bool) -> None`

显隐「执行」主按钮（中断按钮不动）。

检测页「人工标注」模式下不调 YOLO，执行按钮隐藏（与任务详情页
``_sync_detect_mode_ui`` 同口径）；其它步骤一律显示。

##### `set_source(path: Path | str | None) -> None`

设置源；未手动选过输出时，按 :meth:`StepSpec.default_output` 重推输出。

同时把源画进大输入区（已选态）——宿主（模块页 / 拼版页）也走这里，
保证"输入的显示"与"真正的源"永远一致，只有一份事实。

##### `cancel() -> None`

请求中止当前执行。

⚠️ 进度条**不清零也不前进**：能不能真的停下取决于功能层是否检查标记
（见 :meth:`StepKernel.cancel`），此刻说"0%"或"100%"都是骗人，就让
它停在最后一格。真正收尾时 :meth:`_on_failed` / :meth:`_on_finished`
才会改它。

---

## `desktop.steps.flow.constants`

源码：[`desktop/steps/flow/constants.py`](../../desktop/steps/flow/constants.py)

BPMN 命名空间、流程文件名与 XML 限定名小工具。

### 模块常量

| 名称 | 值 |
| --- | --- |
| BPMN_NS | `"http://www.omg.org/spec/BPMN/20100524/MODEL"` |
| BPMNDI_NS | `"http://www.omg.org/spec/BPMN/20100524/DI"` |
| DC_NS | `"http://www.omg.org/spec/DD/20100524/DC"` |
| DI_NS | `"http://www.omg.org/spec/DD/20100524/DI"` |
| GUJI_NS | `"https://guji.tools/bpmn/2025"` |
| BPMN_XSD | `"http://www.omg.org/spec/BPMN/20100524/MODEL/BPMN20.xsd"` |
| FLOW_FILENAME | `"flow.bpmn"` |
| CONDITION_IMPOSITION | `"imposition"` |

---

## `desktop.steps.flow.definition`

源码：[`desktop/steps/flow/definition.py`](../../desktop/steps/flow/definition.py)

一条流程的**运行语义** :class:`FlowDefinition`（阶段序列 + 端口边表）。

### `class FlowDefinition(FlowSerializationPart)`

一条流程：运行阶段节点序列 + 端口级连线表。

- ``stages``：运行阶段名（``STAGE_STEPS`` 的键）按流程顺序排列，**不含**
  start/end 事件（它们只是文件里的图形符号，入口由哨兵连线表达）；
- ``edges``： ``(consumer, port) → [FlowEdge, …]``。同一端口可以同时有
  一条无条件边和若干条条件边（条件命中者优先），但**无条件边至多一条**。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `supplier_of(stage: str, port: str, context: dict[str, bool] \| None=None) -> str \| None` | 按连线解析 ``(stage, port)`` 该由谁供给；没连线返回 ``None``。 |
| `resolve_input(task_dir: Path \| str, stage: str, port: str, context: dict[str, bool] \| None=None) -> Path \| None` | 按连线解析输入**绝对路径**（落点仍查 ports 的表，不另写一份）。 |
| `input_ready(task_dir: Path \| str, stage: str, port: str, context: dict[str, bool] \| None=None) -> bool` | 这个端口的输入**已经就位**吗（落点存在且非空）。 |
| `missing_stages(order: list[str] \| None=None, *, start: str \| None=None) -> list[str]` | 给定顺序，返回**输入还缺上游**的阶段（纯逻辑，不读磁盘）。 |
| `describe(stage: str) -> str` | 一行可读描述（日志/编辑器提示用），产物名走 ports 的中文表。 |
| `stage_slots() -> tuple[StageSlot, ...]` | 把本流程的节点序列投影成**界面步骤条上的格子序列**。 |
| `optional_after(step: str \| None=None) -> int \| None` | 可选节点插在**真实步骤数组的第几位之后**（喂 :class:`StepBar`）。 |
| `slot_of(step: str) -> StageSlot \| None` | 按**界面步骤 key** 找它在本流程里的槽位；不在流程里返回 ``None``。 |
| `bar_index_of(step: str) -> int \| None` | 界面步骤 → 步骤条上的格序（``bar_index``）；不在流程里返回 ``None``。 |
| `step_at(bar_index: int) -> str \| None` | 步骤条格序 → 界面步骤 key（点节点后的反查）。 |
| `contains(stage: str) -> bool` | 这个运行阶段在**本流程**里吗（详情页判断该不该显示某一步用）。 |
| `with_edges(edges: list[FlowEdge]) -> 'FlowDefinition'` | 以本流程为底、替换连线表，返回**新**对象（编辑器改线用）。 |
| `default() -> 'FlowDefinition'` | 默认流程：**从 ports 的静态表派生**，不在这里另写一份连线。 |
| `load(path: Path \| str) -> 'FlowDefinition'` | 从 ``flow.bpmn`` 读回流程定义；文件缺失/结构不对抛 :class:`ValueError`。 |

##### `supplier_of(stage: str, port: str, context: dict[str, bool] | None=None) -> str | None`

按连线解析 ``(stage, port)`` 该由谁供给；没连线返回 ``None``。

选边规则：**条件命中**（``condition`` 在 ``context`` 里为真）的边
优先；否则取无条件边；再没有就 ``None``。与
:func:`desktop.steps.ports.resolve_input` 的 ``overrides`` 语义对齐
（默认流程下两者逐端口相等，自测钉死）。

##### `resolve_input(task_dir: Path | str, stage: str, port: str, context: dict[str, bool] | None=None) -> Path | None`

按连线解析输入**绝对路径**（落点仍查 ports 的表，不另写一份）。

上游是 :data:`~desktop.steps.ports.SUPPLY_TASK_SOURCE` 哨兵时返回
``None``——入口的 PDF 由任务自己供给（``TaskStore.source_copy_path``），
不是任何阶段的产物，与 ports 现状保持一致。

##### `missing_stages(order: list[str] | None=None, *, start: str | None=None) -> list[str]`

给定顺序，返回**输入还缺上游**的阶段（纯逻辑，不读磁盘）。

``order`` 缺省用本流程自己的 :attr:`stages`。语义与
:func:`desktop.steps.ports.missing_stages` 一致，但按**本流程**的
连线判断——自定义流程里换过的连线在这里如实生效。

##### `stage_slots() -> tuple[StageSlot, ...]`

把本流程的节点序列投影成**界面步骤条上的格子序列**。

这是 BPM 驱动界面的唯一入口（``docs/tasks/bpm.md`` 的 M2）：详情页
不再按 ``STAGES`` 四步硬索引寻址，而是查本流程投影出来的槽位表——
自定义流程换了顺序/增删了节点，步骤条与寻址一起跟着变。

折叠规则（**唯一一处**，界面别再自己判断）：

1. ``detect_submit`` 折叠进 ``detect`` 格（它是第二步的第二个动作，
   进度也归第二步）；
2. 同一格重复出现时**保留第一次**的位置；
3. 可选节点（``StepSpec.role == "optional"``，当前只有
   ``imposition``）**不占** ``stack_index`` 的真实步骤区，统一排在
   真实步骤之后，延续既有「伪步骤占最后一位」的约定。

⚠️ 节点里出现未知阶段时跳过而不是炸——流程文件可能来自外部编辑，
界面宁可少一格也不能整页打不开（:meth:`load` 已经拦过一道，这里是
第二道，供运行期绕过 ``load`` 的调用方兜底）。

##### `optional_after(step: str | None=None) -> int | None`

可选节点插在**真实步骤数组的第几位之后**（喂 :class:`StepBar`）。

⚠️ 这与 :attr:`StageSlot.bar_index` **不是一回事**，别混：

- ``bar_index`` 是**步骤条上的格子序号**，含可选节点自己占的那一格
  （默认流程：extract=0/detect=1/rembg=2/imposition=3/print=4）；
- 本方法返回的是**真实步骤列表里的下标**——``StepBar`` 拿到的是
  去掉可选节点的标题序列，它要在这个序列的第 N 项**后面**插入节点。

默认流程：真实步骤 [extract, detect, rembg, print]，可选节点
``imposition`` 在格序里排在 rembg(2) 与 print(4) 之间 ⇒ 插在真实
步骤里下标 2（rembg）之后 ⇒ 返回 **2**。

⚠️ 直接数"``bar_index`` 比可选节点小的真实步骤**个数**"会得 3
（extract/detect/rembg），插到那儿就跑到 print 后面去了——因为
``after`` 指的是**最后一个左邻居的下标**，不是左邻居的个数。

⚠️ 返回值三态（2026-10-07，与 ``FlowDiagram.optional_after`` 同步）：
``None`` = 本流程**没有**可选节点；图里有拼版但它排在**最前**、没有
左邻居时返回 ``-1``——早先这种情况也回 ``None``，``StepBar`` 按"默认
位插到最后"处理，拼版被排到了「PDF排版」后面（任务 #0027）。

##### `default() -> 'FlowDefinition'`

装饰器：`classmethod`

默认流程：**从 ports 的静态表派生**，不在这里另写一份连线。

- 无条件边逐条抄 :data:`~desktop.steps.ports.SUPPLIERS`；
- 条件边从 :func:`desktop.steps.ports.print_input_overrides` 派生：
  覆盖表里哪个端口的供给方和静态表不一样，哪条就是条件边
  （条件名 :data:`CONDITION_IMPOSITION`）——「拼版生效换上游」在
  ports 里已有唯一声明，这里只把它翻译成边；
- 节点顺序 = 消费方在 ``SUPPLIERS`` 里的声明顺序做拓扑稳定排序
  （默认表本身就是依赖序，派生结果与其一致）。

##### `load(path: Path | str) -> 'FlowDefinition'`

装饰器：`classmethod`

从 ``flow.bpmn`` 读回流程定义；文件缺失/结构不对抛 :class:`ValueError`。

⚠️ 宿主（如 :class:`desktop.store.TaskMixin`）对**手编坏文件**应有
兜底（回落默认流程），别让一个写坏的 XML 拖死整个任务。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `default_flow_path(task_dir: Path \| str) -> Path` | 任务目录里流程定义文件的标准位置（``tasks/<任务号>/flow.bpmn``）。 |

---

## `desktop.steps.flow.layout`

源码：[`desktop/steps/flow/layout.py`](../../desktop/steps/flow/layout.py)

流程的**图形布局** :class:`FlowLayout`（纯数据、纯计算，不 import Qt）。

### `class FlowLayout`

流程的**图形布局**：节点框位置 + 连线折点（BPMN DI 段的来源）。

坐标单位是 BPMN ``dc:Bounds`` 的用户单位（1 ≈ 1px，本项目不缩放）。

⚠️ **纯数据、纯计算，不 import Qt**（与本模块其余部分同一约束）：它既是
:meth:`FlowDefinition.to_xml` 写 DI 段的数据源，也是 GUI 画布（需要
``QPointF``）的换算依据。GUI 侧只做类型转换，几何算法**只有这一份**。

- ``boxes``：``节点 id → (x, y, w, h)``，缺节点按 :meth:`auto` 补；
- :meth:`node_box` 返回矩形 :meth:`auto` 生成的节点，:meth:`edge_points`
  返回 :meth:`route` 生成的折点。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `auto(flow: 'FlowDefinition', max_width: float \| None=None) -> 'FlowLayout'` | 默认排布：``start → 节点… → end``。 |
| `widest_row(nodes: list[str], per_row: int) -> float` | 折行后**最宽那一行**的节点带宽度（不含留白，用来把各行居中）。 |
| `node_box(node_id: str) -> tuple[float, float, float, float]` | 节点矩形 ``(x, y, w, h)``；没有就按默认排布补一个。 |
| `has(node_id: str) -> bool` | — |
| `move(node_id: str, x: float, y: float) -> None` | 拖动节点：只改左上角坐标，**尺寸不变**（拖拽不改语义）。 |
| `remove(node_id: str) -> None` | — |
| `edge_points(source: str, consumer: str, landing: int=0, total: int=1) -> list[tuple[float, float]]` | 一条无条件连线的折点（``di:waypoint`` 序列）。 |
| `bypass_points(source: str, consumer: str, landing: int=0, total: int=1) -> list[tuple[float, float]]` | 条件边的折点：**永远绕行**（不因同行就直连）。 |
| `bypass_y() -> float` | 条件边绕行那一行的 y（所有节点下方、留白之内）。 |
| `to_dict() -> dict[str, list[float]]` | — |
| `from_dict(raw: dict \| None) -> 'FlowLayout'` | 从 :meth:`to_dict` 的结构还原；**忽略尺寸为 0 的坏数据**。 |

##### `auto(flow: 'FlowDefinition', max_width: float | None=None) -> 'FlowLayout'`

装饰器：`classmethod`

默认排布：``start → 节点… → end``。

:param max_width:
    ``None``（默认）= 强制**一行到底**，落进 ``flow.bpmn`` 的 DI 段
    用这个——文件里的坐标要稳定可预期，不能随打开它的窗口宽度变。

    给定宽度时**超宽就折行**：默认流程 8 个节点一字排开约 1400px，
    弹窗/面板通常只有 1000 出头，不折行的话右侧节点被横向滚动条
    挡住——用户在"创建任务"弹窗里一眼看不完整个流程，这正是
    入口该做到的事。

有条件边时底部**多留一行** ``BYPASS_ROW``——条件边要从节点底下绕
过去，留白不够那条线会被裁掉（现象是"虚线条件边看不见"）。
折行时每行都按需留绕行空间（绕行路径按行数逐层下移）。

##### `edge_points(source: str, consumer: str, landing: int=0, total: int=1) -> list[tuple[float, float]]`

一条无条件连线的折点（``di:waypoint`` 序列）。

源点取源框**右缘中点**，终点取目标框**左缘中点**——与 GUI 画布
(:mod:`desktop.components.flow_view`) 的画法一致，两边不会画出
两条不一样的线。

- ``landing`` / ``total``：这条边在"进 ``consumer`` 的所有边"里排第
  几、共几条。**必须错开落点**（纵向均分），否则多条边画成同一条线，
  只看得出最后画的那条（默认流程 ``rembg``/``print`` 都有多条入边）。

---

## `desktop.steps.flow.model`

源码：[`desktop/steps/flow/model.py`](../../desktop/steps/flow/model.py)

流程的节点与边：:class:`FlowEdge` / :class:`StageSlot`。

### `class FlowEdge`

一条连线：``supplier`` 阶段的 ``port`` 端口产物喂给 ``consumer`` 阶段。

``condition`` 为 ``None`` 表示**无条件边**（默认路径）；否则是条件名
（如 ``"imposition"``），解析时按上下文标志位决定走不走它。

### `class StageSlot`

**界面槽位**：BPMN 节点折叠到界面步骤条上的一格。

⚠️ 为什么要这层折叠——BPMN 的节点是**运行阶段**，界面步骤条上的格子是
**界面步骤**，两者不是一一对应：

- ``detect_submit`` 是第二步「检测版框」面板上的第二个动作（提交裁图），
  进度也显示在第二步 ⇒ 折叠进 ``detect`` 那一格，不单独占格；
- ``imposition`` 是**条件伪步骤**（``StepSpec.role == "optional"``），
  流程里有它，但界面上是否出现由运行态决定（第三步区域模式为 1 才出现）。

两个下标各管一件事，别混：

- ``bar_index``：在**步骤条上**的显示次序（自定义流程换顺序就变它）；
- ``stack_index``：在 ``control_stack`` / ``preview_stack`` 里的页号。
  真实步骤按流程顺序排名，可选节点统一排在真实步骤之后（沿用既有的
  「伪步骤占最后一位」约定），这样两个栈的**建页顺序不用动**。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `label() -> str` | 步骤条上显示的中文名（已接入的走 :func:`ports.stage_label`）。 |

---

## `desktop.steps.flow.serialization`

源码：[`desktop/steps/flow/serialization.py`](../../desktop/steps/flow/serialization.py)

流程定义的 BPMN 序列化：写 ``flow.bpmn`` / 从文件读回坐标。

### `class FlowSerializationPart`

:class:`FlowDefinition` 的序列化部分（BPMN 2.0 读写）。

只声明本部分要用到的字段，字段本身由 :class:`FlowDefinition` 定义。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `suppliers() -> list[FlowEdge]` | 全部边（扁平化，节点编辑器/自测遍历用）。 |
| `to_xml(layout: 'FlowLayout \| None'=None) -> bytes` | 序列化成 BPMN 2.0 文件（``flow.bpmn`` 的内容）。 |
| `save(path: Path \| str, layout: 'FlowLayout \| None'=None) -> Path` | 原子落盘（写 ``.part`` 再 ``os.replace``，防半截文件）。 |
| `load_layout(path: Path \| str) -> FlowLayout` | 从 ``flow.bpmn`` 的 **DI 段**读回节点坐标（拖拽结果）。 |

##### `to_xml(layout: 'FlowLayout | None'=None) -> bytes`

序列化成 BPMN 2.0 文件（``flow.bpmn`` 的内容）。

结构分两段，**都是 BPMN 2.0 标准件**，不是自定义格式：

- ``bpmn:process``——语义段：``startEvent`` / ``task`` / ``endEvent``
  与 ``sequenceFlow``。连线带**双向引用**：``sourceRef``/``targetRef``
  属性给解析用，``<bpmn:incoming>``/``<bpmn:outgoing>`` 子元素给
  图形工具用（缺了它们，标准 BPMN 渲染器画不出箭头）；
- ``bpmndi:BPMNDiagram``——**图形段（DI）**：每个节点一个
  ``bpmndi:BPMNShape`` 带 ``dc:Bounds``（x/y/width/height），
  每条连线一个 ``bpmndi:BPMNEdge`` 带若干 ``di:waypoint``。

⚠️ 节点坐标**存在 DI 段的 ``dc:Bounds`` 里**，这正是流程编辑器
（含本项目 M4 的拖拽画布）读写布局的标准位置。``layout`` 缺省时给
一份默认横向排布，保证文件在任何工具里打开都有完整图形。

##### `save(path: Path | str, layout: 'FlowLayout | None'=None) -> Path`

原子落盘（写 ``.part`` 再 ``os.replace``，防半截文件）。

``layout`` 缺省给默认排布——文件在任何 BPMN 工具里打开都有完整图形。

##### `load_layout(path: Path | str) -> FlowLayout`

装饰器：`staticmethod`

从 ``flow.bpmn`` 的 **DI 段**读回节点坐标（拖拽结果）。

读不到 / 文件坏 / 缺 DI 段时**回默认排布**并按实际节点集合补全——
布局是"锦上添花"，缺了不该让流程定义整个打不开（:meth:`load` 才负责
语义校验）。

---

## `desktop.steps.kernel`

源码：[`desktop/steps/kernel.py`](../../desktop/steps/kernel.py)

执行内核：把「输入路径 + 输出路径 + 参数」跑成一个后台任务。

用户口径（2026-10-02）：

> 公共组件定义好 API 就行，比如入口文件目录，输出文件目录等；
> 新的功能可以批量处理也可以处理一张图片。

所以这里的 API 只有三样东西——**源（文件或目录）、输出目录、参数**：

    kernel = StepKernel(command_job("rembg"))
    kernel.progress.connect(on_progress)
    kernel.finished.connect(on_finished)   # 参数 = 输出目录
    kernel.failed.connect(on_failed)
    kernel.run(StepRequest(source=src, dest=dst, args=panel.get_args()))

- **单张 / 批量**不是两套代码：源是文件就是单张、是目录就是批量，判断在
  功能层（``FunctionBase.is_file``）里，本内核只负责把路径递下去；
- **与流程无关**：内核不知道自己是第几步、上游是谁——任务管理的那套顺序
  编排留在 ``desktop/pages/taskdetail``，本层只做"跑一步"；
- **不卡界面**：任务跑在 QThread 里，进度/结果经 Qt 信号排队回主线程。

⚠️ 这里跑的是**进程内**线程（与任务流程的子进程隔离不同）。模块页要的是
"点一下就开始、看得见进度"，进程内更轻；崩溃隔离由任务流程那条
``desktop.steps.process.StageProcess`` 负责——两条路各取所需，共用同一份
:class:`StepSpec` 与参数面板。

### `class StepRequest`

一次处理请求：**入口 + 出口 + 参数**（内核唯一认识的输入形状）。

- ``source``：源文件或源目录；``None`` 表示这一步不需要源（罕见）；
- ``dest``：输出目录（或输出文件）；``None`` 表示由功能层自行推导；
- ``args``：参数面板 ``get_args()`` 的结果（不含 input/output）。

### `class StepJob`

一次处理任务：给定请求与进度回调，跑完返回输出路径。

子类只需实现 :meth:`__call__`；抛出的任何异常都会被内核转成 ``failed``
信号（调用方不必自己 try）。

### `class CommandJob(StepJob)`

把 ``functions.get_function(command)`` 包成一个 job。

⚠️ 输出目录**精确生效**：显式把 ``function.outpath`` 设成 ``request.dest``。
不设的话，rembg / cropremove 这类命令会在用户给的目录后再追加一层自己的
子目录（``resolve_final_output_dir`` 的规则），产物落到 ``dest/rembg/``，
调用方按 ``dest/<name>.png`` 找结果就永远找不到（模块页改版前的实测坑）。
显式覆盖后，"输出目录"就真的等于用户选的那个目录——这正是本层对外的承诺。

仍然有命令会**无视**这个覆盖（自己在 ``dest`` 下面再建目录），extract 就是
一个：它的布局由 ``utils.pdf_extract.run_on_input_directory`` 决定，是
``<dest>/<PDF名>/<子目录>/``。这类"命令自己的目录习惯"由 ``after`` 钩子
（见 :func:`extract_job`）擦屁股，而不是让每个调用方各自去认路。

还有一类相反的情况：``artifact_is_file=True`` 的命令（``print``）**不能**被
覆盖——它的 ``--output`` 是目录、``outpath`` 是目录下的**文件**
（``<输出>/output.pdf``），覆盖成目录会拿目录当文件路径写。这种命令由它自己
算 outpath，内核只负责把真正的产物路径回传。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(command: str, after: Callable[[StepRequest], None] \| None=None, artifact_is_file: bool=False)` | — |

### `class CallableJob(StepJob)`

把任意纯函数包成一个 job（拼版走这条路：``compose_doc`` 不是 CLI 命令）。

``fn(request, report) -> str | None``：与 :meth:`StepJob.__call__` 同形。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(fn: Callable[[StepRequest, Report], str \| None])` | — |

### `class StepKernel(QObject)`

一个步骤的执行内核：跑一次 :class:`StepJob`，信号回报进度与结果。

生命周期：``run()`` → ``started`` → 若干 ``progress``/``log`` →
``finished`` 或 ``failed``。同一时刻只允许一次运行（``busy()`` 为真时
``run()`` 直接返回 False，调用方据此提示"上一次还没结束"）。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(job: StepJob \| None, parent=None)` | — |
| `run(request: StepRequest) -> bool` | 起后台线程跑一次；已在跑则返回 False（调用方应提示并放弃本次）。 |
| `cancel() -> None` | 请求中止（尽力而为；能否立刻停下取决于功能层是否检查标记）。 |
| `busy() -> bool` | 是否正在运行（线程还在跑）。 |
| `shutdown(timeout_ms: int=1500) -> None` | 收尾：请求中止并等待线程结束（页面关闭/退出时必须调）。 |

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `command_job(command: str) -> CommandJob` | 按命令名造一个 :class:`CommandJob`（最常用的入口）。 |
| `extract_job() -> CommandJob` | 图片提取的 job：跑 ``extract``，**单 PDF 时把产物平铺到输出目录**。 |
| `job_for(spec) -> StepJob \| None` | 按 :class:`~desktop.steps.spec.StepSpec` 造执行 job（**唯一入口**）。 |
| `callable_job(fn: Callable[[StepRequest, Report], str \| None]) -> CallableJob` | 按纯函数造一个 :class:`CallableJob`。 |

#### `extract_job() -> CommandJob`

图片提取的 job：跑 ``extract``，**单 PDF 时把产物平铺到输出目录**。

⚠️ 为什么需要它（2026-10-02 实测）：``functions.extract`` 按
``<输出>/<PDF名>/images/`` 铺图（``run_on_input_directory``，与 CLI 同源）。

- 源是**目录**（一次多个 PDF）时这是对的做法：每个 PDF 各自一个文件夹，
  否则大家的 ``1.jpg`` 会互相覆盖；
- 源是**单个 PDF**时这层嵌套纯属多余，而且**违背本层"输出目录精确生效"的
  承诺**：用户选的是 ``样书_提取``，图片却在 ``样书_提取/样书/images/``。
  更糟的是下一步——把输出目录直接拖给「去底色」，功能层只扫顶层，报
  "未找到图片文件"（实测：提取 → 去底色连不上）。

所以单 PDF 时把 ``<输出>/<PDF名>/**`` 搬平到 ``<输出>/`` 再删空壳；有同名
文件时**整个不动**（宁可留着嵌套，也不能覆盖或丢文件）。

#### `job_for(spec) -> StepJob | None`

按 :class:`~desktop.steps.spec.StepSpec` 造执行 job（**唯一入口**）。

调用方（模块页 / 将来的批处理界面）不要自己拼 ``command_job``：哪一步需要
额外的收尾（如 extract 的平铺）只有这里知道，散出去就一定会漏。
没有命令的步骤（拼版）返回 ``None``——那种步骤由调用方给 ``CallableJob``。

---

## `desktop.steps.ports.connections`

源码：[`desktop/steps/ports/connections.py`](../../desktop/steps/ports/connections.py)

连线（BPM 的边）与就绪判定：谁供给谁、输入解析、入口判定。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `supplier_of(stage: str, port: str) -> str \| None` | 某阶段某端口由谁供给；没有连线返回 ``None``。 |
| `print_pages_supplier(imposition_active: bool) -> str` | PDF排版（``print``）取图的上游：拼版生效时是 ``imposition``，否则是去底色。 |
| `print_input_overrides(imposition_active: bool) -> dict[tuple[str, str], str]` | 打印阶段的运行时连线覆盖（拼版开关 → 上游换成 imposition）。 |
| `resolve_input(task_dir: Path \| str, stage: str, port: str, overrides: dict[tuple[str, str], str] \| None=None) -> Path \| None` | **按连线**解析某阶段某端口的输入绝对路径。 |
| `input_ready(task_dir: Path \| str, stage: str, port: str, overrides: dict[tuple[str, str], str] \| None=None) -> bool` | 这个端口的输入**已经就位**吗（落点存在且非空）。 |
| `stage_blocking_inputs(diagram, stage: str, active=None) -> tuple[str, ...]` | 这一步在**这张流程图上**真正要等就位的输入端口（就绪判据的唯一来源）。 |
| `node_blocking_inputs(diagram, node_id: str, active=None) -> tuple[str, ...]` | :func:`stage_blocking_inputs` 的**节点粒度**版本（B 方案）。 |
| `is_entry_stage(diagram, stage: str, active=None) -> bool` | 这一步在流程里是不是**入口**（沿图往前没有任何在流程里的阶段）。 |
| `flow_entry_node(diagram) -> str \| None` | **流程的入口节点 id**（沿图往前没有任何产出方），没有则 ``None``。 |
| `flow_entry_stage(diagram) -> str \| None` | **流程的入口阶段**（沿图往前没有任何在流程里的阶段），没有则 ``None``。 |
| `flow_needs_entry_images(diagram) -> bool` | **这条流程**是不是要用户自己提供入口图片（而不是从 PDF 提取）。 |
| `flow_entry_input_kind(diagram) -> str` | 流程**入口这一步**要用户提供什么输入：``"pdf"`` / ``"images"`` / ``""``。 |
| `ports_stage_order(diagram) -> tuple[str, ...]` | 流程图上的可运行阶段（拓扑序）——``is_entry_stage`` 的内部助手。 |
| `resolve_input_with_entry(task_dir: Path \| str, stage: str, port: str, supplier: str \| None, overrides: dict[tuple[str, str], str] \| None=None) -> Path \| None` | 按供给方解析输入路径，并把**入口回落**收在这一处。 |
| `missing_stages(order: list[str], *, start: str \| None=None) -> list[str]` | 给定顺序，返回**输入还缺上游**的阶段（按顺序）。 |
| `describe(stage: str) -> str` | 一行可读描述（``去底色：图片 + 检测框 → 图片``，日志/自测用）。 |

#### `print_pages_supplier(imposition_active: bool) -> str`

PDF排版（``print``）取图的上游：拼版生效时是 ``imposition``，否则是去底色。

⚠️ 抽成函数而不是在 :data:`SUPPLIERS` 里写死，是为了让"拼版生效"这种
**运行态开关**（用户在详情页勾了拼版节点）有一个明确、可测的出口：
BPM 编排时这正是"条件连线"的落点。

#### `print_input_overrides(imposition_active: bool) -> dict[tuple[str, str], str]`

打印阶段的运行时连线覆盖（拼版开关 → 上游换成 imposition）。

传给 :func:`resolve_input` / :func:`input_ready`。⚠️ 返回**新字典**：
调用方可能缓存它，别让一次运行的状态漏进下一次。

#### `resolve_input(task_dir: Path | str, stage: str, port: str, overrides: dict[tuple[str, str], str] | None=None) -> Path | None`

**按连线**解析某阶段某端口的输入绝对路径。

``overrides`` 是 ``{(阶段, 端口): 供给阶段}`` 的运行时覆盖（拼版开关
就是用它），优先级高于 :data:`SUPPLIERS`。解析不出来返回 ``None``。

#### `input_ready(task_dir: Path | str, stage: str, port: str, overrides: dict[tuple[str, str], str] | None=None) -> bool`

这个端口的输入**已经就位**吗（落点存在且非空）。

只看"有没有东西"，不判断内容对不对——那是功能层的事。

#### `stage_blocking_inputs(diagram, stage: str, active=None) -> tuple[str, ...]`

这一步在**这张流程图上**真正要等就位的输入端口（就绪判据的唯一来源）。

:func:`stage_inputs` 回答"这一步**可能**吃什么"（静态声明，来自
``StepSpec.inputs``），本函数回答"**在本流程里**它吃什么"。自定义流程
下两者会分叉，**就绪守卫必须用后者**，否则会出现"守卫比流程还严"：

· **任务自己供给**的端口（``pdf`` ← 任务备份的源 PDF）不在列。它不是某个
  阶段的产物目录，而是任务自己的文件（由 ``_missing_source`` 与 extract
  分支的 ``Path(source_path).exists()`` 负责）。拿它当目录去 ``exists()``
  恒为 ``False`` ⇒「图片提取」永远被判成"输入不齐"，**extract 被自己的
  守卫锁死**（``resolve_input_with_entry`` 对任务哨兵返回 ``None`` 就是
  这个意思：那里没有目录可解析）。
· **本流程里没人产出**的端口不在列。典型：自定义流程把「图片去底色」放
  第一个节点、没有「检测版框」，``boxes`` 就没有供给方——那种流程里
  这一步压根不吃检测数据（去底色固定整图处理，见
  ``functions/text_region.py``），用一个解析不出东西的端口挡它，用户只
  会看到"输入还没就位"的假提示（用户 2026-10-06 报障）。反过来，默认
  流程里 ``boxes`` 的供给方（``detect``）**在**，它照旧是阻塞端口——
  「检测版框」与它的提交仍然要等 extract 跑完。

在列的端口：

· ``pages`` **恒在**：没有上游时它回落到入口图片目录
  （:func:`resolve_input_with_entry`）——"没有上游"不等于"不需要图"。
· 其余（``boxes`` 等）要**图上确实有产出方**才算。

⚠️ 这一步压根不在图上时**照声明返回**：那种情况该由"这一步不在流程里"
那条守卫（``runner`` 里的状态机守卫）来说，端口判据不该抢着给答案。

#### `node_blocking_inputs(diagram, node_id: str, active=None) -> tuple[str, ...]`

:func:`stage_blocking_inputs` 的**节点粒度**版本（B 方案）。

规则与阶段版逐条一致，只是把"本流程里有没有产出方"落到**节点实例**上：
``boxes`` 的产出方从"整阶段有检测节点"细化为"喂给 ``node_id`` 的那个
具体节点"（:meth:`FlowDiagram.nearest_producer_node`）。同阶段只有一个
节点的流程下与阶段版结果相同。

#### `is_entry_stage(diagram, stage: str, active=None) -> bool`

这一步在流程里是不是**入口**（沿图往前没有任何在流程里的阶段）。

判据是"上游有没有活着的阶段"，不是"它是不是 ``extract``"——判后者的
旧写法有一处硬伤：自定义流程把「检测版框」放在第一位时它是入口，可
``extract`` 也不在流程里，两个都"不是"，于是取图无处落地（用户
2026-10-06 报障：没有前置提取时检测页压根没法输入图片）。

与 :meth:`FlowDiagram.nearest_producer` 的区别：那个问"谁给我供给"，
这个只问"我有没有上游"——前者会返回具体阶段，后者只需要一个布尔。

:param diagram: :class:`~desktop.steps.bpmn_diagram.FlowDiagram`；
:param active: 本流程实际要跑的阶段集合（缺省按图求拓扑序）。

#### `flow_entry_node(diagram) -> str | None`

**流程的入口节点 id**（沿图往前没有任何产出方），没有则 ``None``。

⚠️ **入口是"节点"的性质，不是"阶段"的性质**（B 方案，2026-10-17 用户报障）：
用户画的是"图片拼版 → 检测版框 → 图片去底色 → 是否拼版 →(是) 图片拼版 →
PDF排版"，图上有**两个** ``imposition`` 节点。按阶段判"谁没有上游"会被
第二个拼版节点带偏（它有上游 = 图片去底色），于是**任何阶段都不是入口**
⇒ 界面三颗输入按钮全藏、第一步没有任何输入入口（用户原话："图片拼版节点
作为第一个节点，没有输入入口"）。

判据：按**节点拓扑序**取第一个"沿图回溯不到 ``pages`` 产出方"的节点。

⚠️ 认不出阶段的节点（网关/事件/未接入的 task）**不占入口位**——它们不是
可运行的步骤，让它们当"入口"会把输入控件挂到一个没有功能的节点上。

#### `flow_entry_stage(diagram) -> str | None`

**流程的入口阶段**（沿图往前没有任何在流程里的阶段），没有则 ``None``。

用户 2026-10-06：「非图片提取节点如果做第一个节点，输入目前没做好，
应该提醒上传输入目录或者图片」。回答这个问题需要知道"第一步是谁"——
它是入口时，用户要往 :func:`task_input_dir`（``stages/input/``）放图，
界面就该提醒"上传图片"而不是"上传 PDF"。

⚠️ **不能只问"第一个阶段是不是 ``extract``"**：自定义流程把「检测版框」
放第一位时，``extract`` 压根不在流程里，两个都"不是"，于是取图无处落地
（用户 2026-10-06 报障）。判据统一走 :func:`is_entry_stage`（问"有没有
上游"），所以"入口"是一个**图上的性质**，不是某个步骤的名字。

⚠️ 有多个入口时取**拓扑序里的第一个**（入口节点通常不止一个时，用户面对
的是流程的第一格）。全都不是入口（空图/只有孤立终点）⇒ ``None``。

⚠️ **优先按节点判**（:func:`flow_entry_node`）：同一步骤有多个节点时，
按阶段判会被"第二个同类节点有上游"带偏（见那里的说明）。只有节点级判据
给不出答案（例如图坏了）才退回阶段级。

#### `flow_needs_entry_images(diagram) -> bool`

**这条流程**是不是要用户自己提供入口图片（而不是从 PDF 提取）。

判据：流程的入口阶段**不吃源 PDF**。入口阶段的 ``pages`` 输入会回落到
:func:`task_input_dir`（见 :func:`resolve_input_with_entry`），而那个目录
空着的话第一步就无从下手——所以界面要提醒"上传输入目录或者图片"
（用户 2026-10-06）。

⚠️ 入口阶段是 ``extract`` 时**不算**：它吃的是源 PDF，"缺输入"该说
"去补 PDF"（:func:`flow_needs_source_pdf` 那一路），两件事别混。

#### `flow_entry_input_kind(diagram) -> str`

流程**入口这一步**要用户提供什么输入：``"pdf"`` / ``"images"`` / ``""``。

用户 2026-10-06 给输入按钮定的过滤规则，判据**只在这一份实现**：
  ①「图片提取」打头 ⇒ 入口吃源 PDF ⇒ ``"pdf"``——界面**只显示 PDF
    输入**（图片/目录入口整对藏起来）；
  ②检测版框/图片排版/图片去底色/生成PDF 打头 ⇒ 入口不吃 PDF，
    ``pages`` 回落到入口图片目录 ⇒ ``"images"``——**不显示 PDF，只
    显示图片输入和文件夹输入**；
  ③图上没有可运行的入口（空图/打头的节点没接功能）⇒ ``""``——
    **这些输入控件都不存在**。

⚠️ 这些输入控件只属于**第一个流程节点**：非入口步骤的输入来自上游
产物，不配输入控件（规则③）。页头三颗按钮、预览区左下角「＋/📁」、
缺输入提示层全部按返回值过滤，别在界面各处自判。

#### `ports_stage_order(diagram) -> tuple[str, ...]`

流程图上的可运行阶段（拓扑序）——``is_entry_stage`` 的内部助手。

单独抽出来只为让上面那句 ``stage not in ...`` 读起来是"这一步在流程里
吗"，而不是把 ``stage_order()`` 的取用摊进判断表达式里。

#### `resolve_input_with_entry(task_dir: Path | str, stage: str, port: str, supplier: str | None, overrides: dict[tuple[str, str], str] | None=None) -> Path | None`

按供给方解析输入路径，并把**入口回落**收在这一处。

:func:`resolve_input` 是纯端口查表（给自测与不关心流程的场景用）；这里
多做一件事：当 ``supplier`` 解析不出东西（``None``）而这一步吃的是
``pages`` 时，回落到 :func:`task_input_dir`。

⚠️ **回落只认"这一步真的吃 pages"这一个端口**：``boxes`` / ``pdf`` 没有
"用户直接提供"的说法（用户不会手写 boxes.json），让它们也回落等于把
"接口没接好"伪装成"有输入了"，那比报错更难查。
⚠️ 判据必须落在**这个端口自己**身上，不能写成 ``port in stage_inputs(stage)``
——``rembg`` 的输入声明是 ``("pages", "boxes")``，那种写法会让它的
``boxes`` 端口也回落到入口目录，于是"没接检测框"被伪装成"有输入了"
（自测 ``step_ports`` 钉住这一条）。
同理，**产出** pages 的步骤（``extract`` 声明的是 ``("pdf",)``）压根不吃
pages，问它"pages 输入"会拿到入口目录，而它要的其实是那个目录**自己**
（产物落点），两回事。

#### `missing_stages(order: list[str], *, start: str | None=None) -> list[str]`

给定顺序，返回**输入还缺上游**的阶段（按顺序）。

:data:`SUPPLIERS` 是静态声明，它默认"每个上游都跑过"。真要上线 BPM
编排时，用它在执行前先做一次依赖检查：某个阶段的输入端口若由一个
**还没执行**的上游供给，它就是当前不该跑的。

⚠️ 不在这里判断"目录里有没有文件"——那要读磁盘、不是纯逻辑。运行态
的就绪判断走 :func:`input_ready`。

---

## `desktop.steps.ports.constants`

源码：[`desktop/steps/ports/constants.py`](../../desktop/steps/ports/constants.py)

端口 / 落点 / 连线相关的常量表（唯一事实来源，别处不另写一份）。

### 模块常量

| 名称 | 值 |
| --- | --- |
| ARTIFACT_PDF | `"pdf"` |
| ARTIFACT_PAGES | `"pages"` |
| ARTIFACT_BOXES | `"boxes"` |
| ARTIFACT_INPUT | `"input"` |
| SOURCE_PDF_STAGE | `"extract"` |
| GATEWAY_GUARD_STAGE | `"imposition"` |
| SUPPLY_TASK_SOURCE | `"<task>"` |
| SUPPLY_TASK_INPUT | `"<task-input>"` |
| TASK_INPUT_LOCATION | `"stages/input"` |
| IMPOSITION_ANCHOR | `"print"` |

---

## `desktop.steps.ports.declaration`

源码：[`desktop/steps/ports/declaration.py`](../../desktop/steps/ports/declaration.py)

端口声明：某一步吃什么、吐什么，以及端口名与产物类型的翻译。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `artifact_of(port: str) -> str` | 端口名 → 产物类型；未知端口按"页面图片"兜底（别让界面崩）。 |
| `stage_inputs(stage: str) -> tuple[str, ...]` | 这一步**消费**哪些端口（来自 ``StepSpec.inputs``，不另写一份）。 |
| `stage_outputs(stage: str) -> tuple[str, ...]` | 这一步**产出**哪些端口（来自 ``StepSpec.outputs``，不另写一份）。 |
| `action_outputs(stage: str) -> tuple[str, ...]` | **动作级**产出端口：同格的每个动作各自只产一样（:func:`fold_forward` 用）。 |
| `fold_forward(stage: str, port: str) -> str` | 把阶段折到**同格里最靠后的、也产出该端口的动作**。 |
| `stage_label(stage: str) -> str` | 运行阶段 → 流程图节点名（默认走 spec，只有 ``detect_submit`` 单独一句）。 |
| `spec_for_stage(stage: str) -> StepSpec \| None` | 运行阶段 → 它对应的 :class:`StepSpec`（界面查表统一走这里）。 |
| `stage_artifacts(stage: str) -> tuple[str, ...]` | 这一步消费哪些**产物类型**（端口名翻译过来）。 |

#### `stage_inputs(stage: str) -> tuple[str, ...]`

这一步**消费**哪些端口（来自 ``StepSpec.inputs``，不另写一份）。

``detect_submit`` 是"把检测结果定稿"的动作，不重新检测、也不看检测框，
只吃上游的 ``pages``；这里显式覆盖，其余阶段直接取 spec。

#### `stage_outputs(stage: str) -> tuple[str, ...]`

这一步**产出**哪些端口（来自 ``StepSpec.outputs``，不另写一份）。

⚠️ 这是**步骤级**声明：``detect`` 声明 ``("boxes", "pages")``——这一步整体
两样都给（框在"检测"、图在"提交"）。凡是要问"图上这个节点能不能供给某个
端口"（:meth:`FlowDiagram.nearest_producer`）都用它，否则第二步之后的下游
会沿图跳过检测节点、直接去拿提取的原图。

动作级（"这一下具体写了什么文件"）见 :func:`action_outputs`。

#### `action_outputs(stage: str) -> tuple[str, ...]`

**动作级**产出端口：同格的每个动作各自只产一样（:func:`fold_forward` 用）。

``detect`` 那一下只写 ``boxes.json``、``detect_submit`` 才裁图。折返时
必须按这个粒度挑"最靠后的、也产出该端口的动作"，否则 `detect.pages`
会折到 ``detect`` 自己（它声明了 pages，却没有那个落点）。

#### `fold_forward(stage: str, port: str) -> str`

把阶段折到**同格里最靠后的、也产出该端口的动作**。

判定完全从 :data:`STAGE_STEPS`（同格关系）与 :func:`action_outputs`
（**每个动作**产什么）派生，**不另写一张表**：同格里多个阶段都产出该端口时取声明
顺序里最靠后的那个；没有同格伙伴时原样返回。语义与用途见上面那段说明。

#### `stage_label(stage: str) -> str`

运行阶段 → 流程图节点名（默认走 spec，只有 ``detect_submit`` 单独一句）。

页面里凡是"按 stage 给这个阶段起个中文名"（BPMN 节点名、进度/日志文案）
都走本函数，**不要**自己 ``spec_by_key(stage)``——那会在
``detect_submit`` 上拿到 ``None`` 或与 ``detect`` 同名。

#### `spec_for_stage(stage: str) -> StepSpec | None`

运行阶段 → 它对应的 :class:`StepSpec`（界面查表统一走这里）。

⚠️ 这一层映射（:data:`STAGE_STEPS`）在：``detect_submit`` 要拿 ``detect``
的声明（它是同一步骤的第二个动作），而 ``imposition`` 虽是**伪步骤**（不在
``STAGES`` 里）却也有自己的 spec。页面里凡是"按 stage 取这一步的界面元数据"
（按钮文案、控制列宽度、预览控件名、右栏专属区块）都必须走本函数，
**不要**自己 ``spec_by_key(stage)``——那会在 ``detect_submit`` 上拿到 None。

---

## `desktop.steps.ports.locations`

源码：[`desktop/steps/ports/locations.py`](../../desktop/steps/ports/locations.py)

产物落点：每个端口在 ``tasks/<任务号>/`` 下的相对/绝对路径与节点后缀规则。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `location_of(stage: str, port: str) -> str \| None` | 运行阶段某端口的相对落点；没有登记返回 ``None``。 |
| `sanitize_node_id(node_id: str) -> str` | 把节点 id 收成**可安全拼进路径**的名字（只留字母数字与 ``._-``）。 |
| `suffix_last_segment(name: str, suffix: str) -> str` | 在路径**最后一段**插入后缀：目录名加在结尾、文件名加在扩展名前。 |
| `scoped_name(name: str, node_id: str \| None, primary_id: str \| None) -> str` | 按**节点作用域**给一个名字加后缀：主节点/无节点 ⇒ 原名，副本 ⇒ ``~<节点>``。 |
| `node_scope_from_output_dir(dir_name: str) -> str` | 从**产物目录名**里取出节点作用域后缀（``extract~Node_3`` → ``~Node_3``）。 |
| `rembg_methods_path(out_dir) -> Path \| None` | 去底色「每页用了哪种算法」的侧车文件路径（worker / 实时预览共用）。 |
| `copy_location(stage: str, port: str, node_id: str) -> str \| None` | **副本节点**（同阶段第二个及之后的节点）的相对落点；没登记返回 ``None``。 |
| `node_location(stage: str, port: str, node_id: str \| None=None, primary_id: str \| None=None) -> str \| None` | **某节点实例**某端口的相对落点。 |
| `artifact_path(task_dir: Path \| str, stage: str, port: str, node_id: str \| None=None, primary_id: str \| None=None) -> Path \| None` | 产物在任务目录下的**绝对路径**；该阶段没登记这个端口则 ``None``。 |
| `task_input_dir(task_dir: Path \| str) -> Path` | 入口图片目录的绝对路径（``tasks/<任务号>/stages/input/``）。 |

#### `sanitize_node_id(node_id: str) -> str`

把节点 id 收成**可安全拼进路径**的名字（只留字母数字与 ``._-``）。

BPMN 节点 id 一般是 ``Node_7`` / ``Activity_1a2b`` 这种安全形状，但用户在
bpmn.io 里能把它改成任意字符串——拼进路径前必须洗一道，否则 ``/`` 或 ``\``
会把落点引到别的目录（副本产物跑到任务目录之外）。

#### `suffix_last_segment(name: str, suffix: str) -> str`

在路径**最后一段**插入后缀：目录名加在结尾、文件名加在扩展名前。

- ``stages/extract`` → ``stages/extract~X``
- ``boxes.json`` → ``boxes~X.json``
- ``stages/print/print.pdf`` → ``stages/print/print~X.pdf``
- 裸文件名 ``pages.json`` → ``pages~X.json``（没有 ``/`` 时 ``head`` 为空）

这是"副本产物怎么命名"的**唯一一处**实现：任务目录里的每一种按节点隔离的
文件（阶段产物目录 / ``boxes.json`` / ``pages.json`` / ``drafts/<阶段>.json``）
都走它，规则不会各写一份。

#### `scoped_name(name: str, node_id: str | None, primary_id: str | None) -> str`

按**节点作用域**给一个名字加后缀：主节点/无节点 ⇒ 原名，副本 ⇒ ``~<节点>``。

⚠️ **主节点零迁移**：同阶段恰好一个节点时（=所有现存任务与默认流程）
名字与改造前**逐字节相同**，没有任何文件需要搬家。

#### `node_scope_from_output_dir(dir_name: str) -> str`

从**产物目录名**里取出节点作用域后缀（``extract~Node_3`` → ``~Node_3``）。

场景：worker 子进程（如 ``stages/rembg_stage.py``）拿不到 store，也读不到
流程图，只能从它写入的产物落点 ``out_dir.name`` 反推节点作用域，好把**缩略
图缓存目录**（``thumbnails/<名>[~<节点>]``）算成与产物同一份作用域。

无后缀（主节点/单节点流程）⇒ 返回 ``""``。⚠️ 节点 id 经
:func:`sanitize_node_id` 洗过 ⇒ **不含 ``~``**，所以按最后一个 ``~`` 切分是
安全的：``~`` 只会出现在"主名~节点"这一处。

#### `rembg_methods_path(out_dir) -> Path | None`

去底色「每页用了哪种算法」的侧车文件路径（worker / 实时预览共用）。

落点与 ``rembg_offsets[~节点].json`` 同级，都在**任务状态目录**：
``tasks/<任务号>/state/rembg_methods[~节点].json``，值是 ``{页名: 算法 key}``。

只在 ``stages/`` 下的真实任务产物目录返回路径；模块页/自测的临时输出目录
（父目录不叫 ``stages``）返回 ``None``——那里不该凭空长出一个任务侧车文件。

#### `copy_location(stage: str, port: str, node_id: str) -> str | None`

**副本节点**（同阶段第二个及之后的节点）的相对落点；没登记返回 ``None``。

规则：在主落点的**最后一段**插入 ``~<node_id>``——目录名结尾加后缀、文件名
在扩展名前加后缀：

- ``stages/extract`` → ``stages/extract~Node_3``
- ``boxes.json`` → ``boxes~Node_3.json``
- ``stages/print/print.pdf`` → ``stages/print/print~Node_3.pdf``

⚠️ **主节点沿用旧落点**（:func:`node_location`），所以"同阶段恰好一个节点"
的现存任务与默认流程**零迁移**——只有第二个及之后的节点才落到副本落点。

#### `node_location(stage: str, port: str, node_id: str | None=None, primary_id: str | None=None) -> str | None`

**某节点实例**某端口的相对落点。

``node_id`` 空、或等于该阶段的 ``primary_id``（主节点）⇒ 旧落点（零迁移）；
否则 ⇒ 副本落点（:func:`copy_location`）。没登记该端口返回 ``None``。

#### `artifact_path(task_dir: Path | str, stage: str, port: str, node_id: str | None=None, primary_id: str | None=None) -> Path | None`

产物在任务目录下的**绝对路径**；该阶段没登记这个端口则 ``None``。

``task_dir`` 传 ``tasks/<任务号>/``（不是数据根）。

``node_id`` / ``primary_id`` 给定时按 :func:`node_location` 支持**多节点**
（同阶段副本落到带 ``~<node_id>`` 后缀的副本落点）；不给则恒取旧落点
（单节点场景与改造前逐字节一致）。

#### `task_input_dir(task_dir: Path | str) -> Path`

入口图片目录的绝对路径（``tasks/<任务号>/stages/input/``）。

⚠️ **目录不需要事先存在**：它是"用户往里放图"的地方，任务刚建出来时
本来就是空的。判"有没有图"要看里面有没有图片文件，别只看目录在不在。

---

## `desktop.steps.ports.nodes`

源码：[`desktop/steps/ports/nodes.py`](../../desktop/steps/ports/nodes.py)

图上的节点语义：源 PDF、配对删除、悬空事件/网关、流程要什么输入。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `source_pdf_node_ids(diagram) -> tuple[str, ...]` | 图里代表「源 PDF」的节点 id（没有则空元组）。 |
| `is_source_pdf_node(diagram, node_id: str) -> bool` | 这个节点是不是「源 PDF」（图上那个入口事件）。 |
| `paired_node_for_stage(diagram, node_id: str) -> str \| None` | 删掉 ``node_id`` 时**该一起删掉**的配对节点 id；没有则 ``None``。 |
| `orphaned_end_event_ids(diagram, *node_ids: str) -> tuple[str, ...]` | 删掉 ``node_ids`` 后会**悬空**的结束事件 id；没有则空元组。 |
| `orphaned_gateway_ids(diagram, *node_ids: str) -> tuple[str, ...]` | 删掉 ``node_ids`` 后会**失去依附对象**的「是否拼版」网关 id；没有则空元组。 |
| `flow_needs_source_pdf(diagram) -> bool` | **这条流程**里有没有直接吃源 PDF 的阶段吗（要问图，别写死）。 |
| `flow_crops_pages(diagram) -> bool` | 这条流程里页面会不会被「检测版框」的提交**逐框裁开**。 |

#### `source_pdf_node_ids(diagram) -> tuple[str, ...]`

图里代表「源 PDF」的节点 id（没有则空元组）。

认法有两条，任一命中即可：

1. **事件型**节点（``startEvent``）——BPMN 里流程入口就是它；
2. **名字**在 :data:`SOURCE_PDF_NODE_NAMES` 里——用户可以把它改名，
   事件型仍是主判据；名字判据兜住"被改成 task 型"或用户自己画的。

⚠️ **别按 stage 判**：「源 PDF」没有 ``stage``（它不是运行阶段，
:data:`desktop.steps.ports.SUPPLY_TASK_SOURCE` 才是它的语义标记）。

#### `paired_node_for_stage(diagram, node_id: str) -> str | None`

删掉 ``node_id`` 时**该一起删掉**的配对节点 id；没有则 ``None``。

用户 2026-10-06：

> 流程编辑中，如果删除了 上传pdf或者 pdf图片提取中的一个，
> 另外���个的存在没有意义，因此需要同步删除另外一个

成对关系是双向的：

- 删「源 PDF」事件 ⇒ 一并删 ``extract`` 节点；
- 删 ``extract`` 节点 ⇒ 一并删「源 PDF」事件。

⚠️ **只删一个会留下坏图**：留着 startEvent 时第一步的``pages`` 沿图回溯
不到任何产出者，界面就一直催"上传图片"；留着 extract 时它吃的是
:data:`SUPPLY_TASK_SOURCE`（任务源 PDF），而界面上那个 PDF 图标会**仍然
亮着**催你上传——正是用户说的"不需要 PDF 上传图标"。

⚠️ 返回 ``None``（而不是"没有配对就不删"里的空字符串）表示"无配对"；
调用方**必须自己再判一次** ``extract`` 节点是否真的在图里（可能已经被
用户先删了），别假定它一定存在。

#### `orphaned_end_event_ids(diagram, *node_ids: str) -> tuple[str, ...]`

删掉 ``node_ids`` 后会**悬空**的结束事件 id；没有则空元组。

用户 2026-10-07：

> 流程图编辑中，生成PDF附在PDF排版，如果删除了PDF排版，
> 那么生成PDF就一定不存在

默认流程里「生成PDF」是挂在「PDF排版」（``print``）后面的**结束事件**
——它不进拓扑序、没有运行语义，唯一意义是图示"流程在此收尾"。
「PDF排版」一删它就一条入线不剩，留着是句谎话：图上写着"生成PDF"，
流程却不再产出 PDF。

⚠️ 同名不同物（用户同日定的口径）：**步骤名**已改成「PDF排版」，与流程图
那一格统一；而「生成PDF」现在只指两样东西——**结束事件**的名字，与**执行
按钮**的文案（``StepSpec.run_label`` / ``run_button_text``）。

⚠️ 判据是**图上的性质**（入线是否全部来自将被删的节点），**不按名字
认「生成PDF」**——用户改了名、自己画的收尾事件同理；反之「图片拼版」
被删时「生成PDF」的入线还剩「PDF排版」那条，不跟着删。

⚠️ 只收**入线非空**的结束事件：本来就悬空的事件不是这次删除造成的，
不归这里管（别借删除顺手清扫，删除面越界）。

#### `orphaned_gateway_ids(diagram, *node_ids: str) -> tuple[str, ...]`

删掉 ``node_ids`` 后会**失去依附对象**的「是否拼版」网关 id；没有则空元组。

用户 2026-10-08：

> 是否拼版依附拼版……因此删除左侧的判断 gateway、顶部的添加判断按钮

图上的排他网关就是「是否拼版」这个判断（见 :data:`GATEWAY_GUARD_STAGE`）：
它问的问题只对「图片拼版」这一步成立。删掉「图片拼版」之后，网关的两条
分支里有一条已经悬空（``remove_node`` 会连带删掉那半条线），剩下一个
"无条件放行"的菱形——图上写着"是否拼版"，流程里却已经没有拼版这一步，
留着就是误导。所以跟着删。

⚠️ **反方向不删**（用户同日的前一条口径："图片拼版可以不需要判断是否拼版"）：
删网关不动「图片拼版」——那一步照跑，只是不再画那个分支。

⚠️ 判据只看"删完之后图里**还剩不剩** ``imposition``"，**不看网关连在谁身上**：
网关是这一步的附属图形（不是独立组件），一个流程里本就只该有一个
（网关问的是同一件事，问两遍没有意义）。

#### `flow_needs_source_pdf(diagram) -> bool`

**这条流程**里有没有直接吃源 PDF 的阶段吗（要问图，别写死）。
⚠️ **两处界面问的是同一个问题**（用户 2026-10-06）：
  ①创建任务页——"流程要 PDF 而用户没给，是否问一句"；
  ②任务详情页——"流程要 PDF 而这个任务还没源文件，按钮该高亮 + 顶部
  该红字提示 + 进页面该弹窗"。所以这个判据**只有这一份实现**，
  别在两个页面各写一遍（漂移起来是"创建时问了、详情页却不提示"）。

阶段→"要不要源 PDF"走 :meth:`StepSpec.needs_source_pdf`（端口声明
``inputs`` 含 ``pdf``）；⚠️ **别拿** ``input_noun()`` 判——它是给人看的
称呼，四步里三步都写着"选择图片"，用它会把去底色/PDF排版也算进去
（它们吃的是上游产出的页，不是用户的文件）。

:param diagram: :class:`~desktop.steps.bpmn_diagram.FlowDiagram`；
    空图/``None`` 一律 False（没有流程就没有"要不要"可言）。

#### `flow_crops_pages(diagram) -> bool`

这条流程里页面会不会被「检测版框」的提交**逐框裁开**。

2026-10-22 起没有 area：有检测节点就一定会逐框裁图（半幅 ``-l``/``-r``）。
凡是要问"这一步拿到的图是整页还是裁好的框"的地方都用本函数，别各写一份
"流程里有没有 detect 节点"。

``imposition`` 那一格传 False（条件不满足时被剔除，与答案无关）。
空图 / 没有 detect ⇒ False（＝图是整页的）。

---

## `desktop.steps.process`

源码：[`desktop/steps/process.py`](../../desktop/steps/process.py)

子进程传输层：把 worker 子进程的启动、看门狗与收尾收成一个可复用零件。

**为什么在"共用步骤组件层"里**：任务详情页原先自己攥着这坨代码
（``StageRunnerMixin`` 里一百多行 QProcess/看门狗/兜底收尾），它和页面耦合在
一起，谁都复用不了。抽到本模块后，它只依赖 Qt，不知道"第几步""任务是什么"，
于是和 :mod:`desktop.steps.kernel`（进程内执行内核）并列成为这一层的两种
"把一步跑起来"的方式：

- :class:`~desktop.steps.kernel.StepKernel`：**进程内**线程，轻，模块页用；
- :class:`StageProcess`：**子进程**隔离，重，任务管理用（torch 崩溃不带走
  GUI、能真正 kill 掉）。

职责边界（有意划在这里）：

- 本类**只做传输**：起进程、把管道里的**原始字节**转出来、Windows 偶发丢
  ``finished`` 时用看门狗兜底、保证"完成"只报一次；
- **不解析** stdout 的 JSON Lines、不认 stderr 里哪行像错误、不碰 runs.json
  ——那些是宿主的业务（写运行记录、刷进度条、落 boxes.json），放这里会让
  本类重新长出"任务流程"的触手，也就失去了复用价值。

### `class StageProcess(QObject)`

一个阶段子进程：起进程、转字节流、兜底收尾。

信号（全部在**主线程**发出）：

- ``stdout(bytes)``：标准输出的**原始字节**（宿主自己做半行重组与 JSON 解析）；
- ``stderr(bytes)``：标准错误的原始字节（宿主决定哪行算错误）；
- ``started()``：进程真的起来了；
- ``finished(int, object)``：``(退出码, exit_status)``，**保证只发一次**；
- ``process_error(object)``：QProcess 报的错（含启动失败）；
- ``stalled(float)``：已 N 分钟没有任何输出（只提醒，不自动杀）；
- ``unclean_exit()``：OS 进程已退出、Qt 却没能正常收尾（看门狗兜底）；
  宿主据此把"未正常收尾"记成失败原因——本类只报"发生了"，不管怎么记。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(parent=None, stall_warn_s: float \| None=None)` | — |
| `process() -> QProcess \| None` | 底层 ``QProcess``（宿主用它查状态/杀进程；测试也按它等待）。 |
| `running() -> bool` | 进程是否还在跑。 |
| `start(program: str, arguments: list[str], workdir: Path \| str \| None=None, env: QProcessEnvironment \| None=None) -> QProcess` | 起子进程并接好输出/看门狗；返回底层 ``QProcess``。 |
| `kill() -> None` | 杀掉子进程（不等待；等待由宿主决定）。 |

##### `start(program: str, arguments: list[str], workdir: Path | str | None=None, env: QProcessEnvironment | None=None) -> QProcess`

起子进程并接好输出/看门狗；返回底层 ``QProcess``。

调用方通常紧接着把返回值存到自己的属性上（既有测试按
``page.process`` 取进程）。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `worker_arguments(config_path: Path) -> list[str]` | 按运行环境给出启动 worker 子进程的参数表。 |
| `worker_env() -> QProcessEnvironment` | 子进程强制 UTF-8：GUI 按 UTF-8 解析 JSON Lines，CLI 输出含 emoji。 |

#### `worker_arguments(config_path: Path) -> list[str]`

按运行环境给出启动 worker 子进程的参数表。

- 打包（``sys.frozen``）：主程序即入口，``--worker --config`` 路由到步骤执行；
- 源码：按模块启动（``-m desktop.worker``），不依赖入口文件名（``desktop.py``
  改名无影响），工作目录必须是项目根（能解析出 ``desktop`` 包的那一级）。

---

## `desktop.steps.scheduler`

源码：[`desktop/steps/scheduler.py`](../../desktop/steps/scheduler.py)

流程**状态机**：把"下一步跑什么"从端口级依赖图简化成有序阶段表。

## 为什么不用旧的边表

旧做法（:class:`desktop.steps.flow.FlowDefinition`）把流程表达成**端口级
依赖图** ``(consumer, port) → supplier``，回答"这一步去谁那儿取产物"。它能
表达任意拓扑，但代价是：推出"下一步该跑谁"要走一堆图算法，判"能不能跳过"
还要看每个端口的供给方就位没有——用户 2026-10-05 的原话：

> 后端驱动可以使用状态机来实现，bpm 流程引擎太复杂

所以这里换一条更简单的路：

- **顺序**由 BPMN 图的拓扑序给定（:meth:`FlowDiagram.stage_order`）；
- **跳过**只看两件事：这一步在不在图里、它的条件是否满足；
- **分支**用一张极小的条件表（``CONDITIONS``），不引入表达式引擎。

产物路径仍走 :data:`desktop.steps.ports` 的落点表（那是"文件放哪儿"的
事实，与"谁先谁后"无关），所以状态机不需要自己算路径。

## 状态与迁移

::

    PENDING --can_run--> READY --进入--> RUNNING --完成--> DONE
                                          |
                                          +--失败--> FAILED --重试--> READY

**跳过**（SKIP）只发生在"这一步不在流程图里"或"条件不满足"两种情况；
其余阶段即使上游没跑，也允许**单独重跑**（用户常要改完参数只重做一步），
所以 :meth:`Scheduler.missing_inputs` 只做**提示**，不做硬拦截。

⚠️ 纯逻辑、**不 import Qt**——可以被 worker 子进程与自测导入。

### 模块常量

| 名称 | 值 |
| --- | --- |
| PENDING | `"pending"` |
| READY | `"ready"` |
| RUNNING | `"running"` |
| DONE | `"done"` |
| SKIPPED | `"skipped"` |
| FAILED | `"failed"` |
| DEFAULT_TEMPLATE | `"task_default.bpmn"` |

### `class StageState`

一个阶段在状态机里的当前状态。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `is_finished() -> bool` | 这一步**不用再跑了**（跑完或跳过）。 |

### `class Scheduler`

按 BPMN 图的顺序推进阶段的小状态机。

用法::

    sched = Scheduler.from_diagram(diagram, flags={"imposition": True})
    sched.nodes                  # 本流程要跑的节点（拓扑序，(node_id, stage)）
    sched.stages                 # 折叠同阶段后的阶段（旧调用方的兼容面）
    sched.next_stage("detect")   # -> "imposition"
    sched.mark("extract", DONE)

``flags`` 是条件开关表（如 ``{"imposition": True}``）；没给的条件按
**False** 处理——条件分支默认不走（拼版是可选步骤，默认不做）。

⚠️ **B 方案（2026-10-17）：状态单元是「节点实例」而非「阶段」**（用户
"图片拼版/检测版框/图片去底色/PDF排版这些节点可以有多个"）。同类型
步骤可以放多个节点，它们彼此独立。所以 :attr:`nodes` 才是真源，:attr:`stages`
只是它的**去重投影**（保留给还没改到节点粒度的旧调用方）。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `stages() -> tuple[str, ...]` | 折叠同阶段后的阶段序列（**兼容面**：旧调用方按 stage 寻址）。 |
| `from_diagram(diagram: FlowDiagram, flags: dict[str, bool] \| None=None) -> 'Scheduler'` | 从流程图建状态机：顺序取**节点**拓扑序，条件不满足的阶段直接剔除。 |
| `default(flags: dict[str, bool] \| None=None) -> 'Scheduler'` | 默认流程的状态机（没有任务 / 读不到文件时的兜底）。 |
| `node_ids() -> tuple[str, ...]` | 本流程要跑的**节点实例** id（拓扑序）——界面按它给每节点建一页。 |
| `nodes_of(stage: str) -> tuple[str, ...]` | 本流程里属于该阶段的**全部**节点 id（保序）——同类型多节点各独立。 |
| `state_of(stage: str) -> str` | 阶段状态；不在本流程里返回 :data:`SKIPPED`。 |
| `mark(stage: str, state: str) -> None` | 置状态（未知阶段不写：它本来就不在流程里）。 |
| `is_runnable(stage: str) -> bool` | 这一步**当前**能不能跑（在流程里、且没跑完/没跳）。 |
| `next_stage(current: str \| None=None) -> str \| None` | ``current`` 之后**第一个还没完成**的阶段；没有了返回 ``None``。 |
| `first_pending() -> str \| None` | 从头找第一个还没完成的阶段（"该从哪儿开始跑"）。 |
| `progress() -> tuple[int, int]` | ``(已完成数, 总数)``——含跳过（跳过的算已完成，进度条才会满）。 |
| `missing_inputs(task_dir, stage: str, port_names: dict[str, str] \| None=None) -> list[str]` | 这一步的哪些输入还没就位（**只用于提示**，不拦执行）。 |
| `to_dict() -> dict` | 给界面用的快照（JSON 友好）。 |

##### `stages() -> tuple[str, ...]`

装饰器：`property`

折叠同阶段后的阶段序列（**兼容面**：旧调用方按 stage 寻址）。

取自 :attr:`nodes` 的**去重投影**（保留首次出现的位置）。B 方案里
运行时按 ``node_id`` 寻址，本属性只服务还没改到节点粒度的调用方——
同阶段多个节点时它们会折叠成一个阶段（旧行为）。

##### `from_diagram(diagram: FlowDiagram, flags: dict[str, bool] | None=None) -> 'Scheduler'`

装饰器：`classmethod`

从流程图建状态机：顺序取**节点**拓扑序，条件不满足的阶段直接剔除。

⚠️ 顺序来自 :meth:`FlowDiagram.node_order`（``(node_id, stage)``，
**不折叠同阶段**）——同类型多个节点各占一个状态单元，它们彼此独立。

##### `default(flags: dict[str, bool] | None=None) -> 'Scheduler'`

装饰器：`classmethod`

默认流程的状态机（没有任务 / 读不到文件时的兜底）。

读 :func:`default_template_path` 指向的模板文件——**默认流程也是
一份 bpmn 文件**，不在这里用代码写第二份顺序（否则"文件是真源"
就成了空话：改文件、默认流程却不变）。

模板缺失/损坏时返回**空状态机**（``stages=()``），调用方按"没有
流程"处理；不在这里编一份顺序兜底，免得又变成第二份事实。

##### `next_stage(current: str | None=None) -> str | None`

``current`` 之后**第一个还没完成**的阶段；没有了返回 ``None``。

⚠️ 不看"依赖就位没有"——那是 :meth:`missing_inputs` 的提示职责。
用户改完参数常要只重跑一步，硬拦会挡住合法操作。

##### `missing_inputs(task_dir, stage: str, port_names: dict[str, str] | None=None) -> list[str]`

这一步的哪些输入还没就位（**只用于提示**，不拦执行）。

``port_names`` 是端口 → 落点目录/文件名的映射（默认查 ports 的
``PORT_ARTIFACTS``）。返回空列表 = 都齐了。

⚠️ **别拿它当"能不能跑"的判据**（它现在没有生产调用方，只剩自测在碰）：
它把 ``PORT_ARTIFACTS`` 的**产物类型**（``"pages"``/``"boxes"``）当成
相对目录直接拼到任务目录上，跟 ports 的落点表（``STAGE_LOCATIONS``）
和按图求解的 :func:`~desktop.store.tasks.TaskMixin.stage_input` 对不上，
两者永远不会一致。真正的就绪判据是
:func:`desktop.steps.ports.stage_blocking_inputs`（经
:meth:`~desktop.store.tasks.TaskMixin.required_stage_inputs`）。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `default_template_path()` | 默认流程模板文件的标准位置。 |
| `load_default_diagram() -> FlowDiagram` | 读默认流程模板 → :class:`FlowDiagram`；读不到返回**空图**。 |

#### `default_template_path()`

默认流程模板文件的标准位置。

用 :func:`desktop.utils.files.package_dir` 而非 ``project_root``：打包后
``desktop`` 在 PYZ 里、磁盘上没有真实目录，模板由 spec 的 ``datas``
落到 ``_internal/desktop/static/``，正是这里的返回值。

#### `load_default_diagram() -> FlowDiagram`

读默认流程模板 → :class:`FlowDiagram`；读不到返回**空图**。

⚠️ 读不到**不抛异常**：没有模板时程序该照常启动（界面少几个步骤而已），
不该整个打不开。调用方用 ``not diagram.nodes`` 判空。

---

## `desktop.steps.source_zone.constants`

源码：[`desktop/steps/source_zone/constants.py`](../../desktop/steps/source_zone/constants.py)

大输入区的尺寸/留白常量。

### 模块常量

| 名称 | 值 |
| --- | --- |
| EMPTY_HEIGHT | `168` |
| FILLED_HEIGHT | `74` |
| ICON_BOX | `30` |
| CLOSE_BOX | `26` |
| BUTTON_HEIGHT | `30` |
| BUTTON_GAP | `10` |
| SOLO_HEIGHT | `320` |
| SOLO_MIN_WIDTH | `360` |

---

## `desktop.steps.source_zone.events`

源码：[`desktop/steps/source_zone/events.py`](../../desktop/steps/source_zone/events.py)

大输入区的事件入口：拖拽 / 键盘 / 鼠标。

### `class SourceZone(_SourceZoneBase)`

一个步骤的**大输入区**：拖入 / 点选文件或文件夹（自绘，可清空）。

信号：

- ``paths_chosen(list)``：用户拖入或选中了一批路径（``list[str]``，**原始**，
  未做任何合法性判断）；空拖拽不会发。
- ``cleared()``：用户点了右上角的清空。
- ``rejected(str)``：**控件自己没能完成这次选择**（如选择对话框根本打不开）
  —— 一句给用户看的话。调用方通常转成页头的 toast/状态行。

⚠️ **"用户取消了对话框"不算 rejected**（用户2026-10-04）：那是"我什么都没
选"，弹提示是噪声。**"给的东西一步都跑不了"也不走这里**——那属于归一化
层的判断，由 :meth:`StepSpec.resolve_source` 给出理由并经宿主的 ``status``
通道呈现（见 :meth:`offer`）。

显示与语义分离：``set_source()`` 只负责"把现在选中的源画出来"，不发信号，
因此宿主（:class:`~desktop.steps.control.StepControl`）说了算——它才是
"文件/目录 → 一个源"的归一化权威。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `paths_from_mime(mime) -> list[str]` | 从拖拽数据里取**本地**路径（URL 形式的文件/文件夹，非本地的丢掉）。 |
| `dragEnterEvent(event) -> None` | 有东西拖上来：认得本地文件/文件夹就收，并亮起来。 |
| `dragMoveEvent(event) -> None` | 拖拽移动中：保持接受（Qt 要求显式接受才会给 drop）。 |
| `dragLeaveEvent(event) -> None` | 拖出控件：熄灭高亮。 |
| `dropEvent(event) -> None` | 松手放下：把原始路径交给宿主。 |
| `enterEvent(event) -> None` | 鼠标进来：底色淡一档（可点的暗示）。 |
| `leaveEvent(event) -> None` | 鼠标离开：恢复底色。 |
| `keyPressEvent(event) -> None` | 回车/空格 = 点一下（键盘可达）。 |
| `mousePressEvent(event) -> None` | 点清空 = 清空；点已选态的 ✕ = 清空；点其余任何地方 = 换源（开对话框）。 |

##### `paths_from_mime(mime) -> list[str]`

装饰器：`staticmethod`

从拖拽数据里取**本地**路径（URL 形式的文件/文件夹，非本地的丢掉）。

单独抽成 staticmethod 是为了能直接单测——不用去合成 Qt 拖拽事件。

##### `mousePressEvent(event) -> None`

点清空 = 清空；点已选态的 ✕ = 清空；点其余任何地方 = 换源（开对话框）。

⚠️ **已选态"点哪都能换源"是 2026-10-03 改回来的**（此前是"只有右上角那枚
「更换」按钮能点"，因为担心用户只是想点空白让控件失焦）。改回来的理由是
用户报「更换点了没反应」：那一枚按钮是**子控件**（见 :meth:`_build_buttons`），
它能否收到点击取决于几何是否已随布局重排——一旦布局晚一步（懒构造的模块页
正是如此），按钮画出来了却还不在正确位置，事件就落到了父控件上，而父控件
那时又什么都不做 ⇒ 用户看到的就是"点了完全没反应"。

把整条已选态都做成入口，就**不再依赖任何子控件的几何**：无论按钮在哪、
是否被盖住，点这块区域都能换源。右上角 ✕ 优先（它更靠右、语义不同）。

---

## `desktop.steps.spec.catalog`

源码：[`desktop/steps/spec/catalog.py`](../../desktop/steps/spec/catalog.py)

步骤清单 :data:`SPECS` 及由它派生的主链 / 可选节点 / 导航清单。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `spec_by_key(key: str) -> StepSpec \| None` | 按 key 取步骤元数据；不存在返回 ``None``。 |

---

## `desktop.steps.spec.constants`

源码：[`desktop/steps/spec/constants.py`](../../desktop/steps/spec/constants.py)

步骤元数据的共享常量：文件过滤串 / 后缀正则 / 自动下钻层数。

### 模块常量

| 名称 | 值 |
| --- | --- |
| IMAGE_FILTER | `"图片 (*.jpg *.jpeg *.png *.bmp *.tif *.tiff *.webp)"` |
| PDF_FILTER | `"PDF/DjVu 文件 (*.pdf *.djvu *.djv)"` |
| AUTO_DESCEND_DEPTH | `2` |

---

## `desktop.steps.spec.step_spec`

源码：[`desktop/steps/spec/step_spec.py`](../../desktop/steps/spec/step_spec.py)

一个处理步骤的元数据 :class:`StepSpec`（纯逻辑、不 import Qt）。

### `class StepSpec`

一个处理步骤的元数据（不可变，可当字典键/常量用）。

字段含义：

- ``key``：唯一路由键，与 ``desktop.modules.MODULES`` 的 key 同名同义；
- ``command``：``functions.get_function`` 的命令名；``None`` 表示这一步
  不是 CLI 命令（如拼版是纯函数 ``compose_doc``，由调用方给 job）；
- ``title``：**模块页头大标题**的名字（"图片提取"）。⚠️ 左侧导航那一列
  用自己的 ``nav_title``（见下），磁盘目录用 ``disk_key()``——三者互不相干；
- ``nav_title``：**左侧导航条目**的名字（空则用 ``title``）；
- ``subtitle``：**模块页头副标题**（"选择一个 PDF（…），把每页渲染成图片"）；
- ``nav_tooltip``：**导航条目悬停提示**（空则用 ``subtitle``）；
- ``nav_icon``：**导航条目图标**（``FluentIcon`` 成员名；或 ``svg:名字``
  引用 ``desktop.ui.icons.CustomIcon`` 的自绘图——内置图标没有的图形），
  由 ``desktop.ui.icons.resolve_nav_icon`` 统一解析；
- ``panel``：参数面板**类名**（``desktop.components.panels`` 里的名字）；
  ``None`` 表示这一步没有可调参数；
- ``pick_label``：源选择对话框的标题（"选择 PDF" / "选择图片"）；
- ``run_label``：执行按钮文案（空则回落到"开始 + 标题"）；
- ``file_filter``：``QFileDialog`` 的文件过滤串，**同时是后缀的唯一来源**
  （见 :meth:`suffixes`）；
- ``accepts_dir``：源能不能直接是目录（拖进来一个文件夹算不算一个源）；
- ``allow_multi``：对话框允许一次多选（拖拽天然支持多选，此项只管对话框）；
- ``flat_output``：单源时要不要把产物**平铺到输出目录根下**。置 ``True`` 的
  只有 ``extract``——它的命令习惯是 ``<输出>/<PDF名>/images/``（见
  :func:`desktop.steps.kernel.job_for`），单 PDF 时这层嵌套既多余又断链；
- ``artifact_is_file``：这一步的产物是**单个文件**（而不是一目录文件）。
  ``print`` 为 ``True``——它的 ``--output`` 是**目录**，文件名由命令自己在其下
  取（``<输出>/output.pdf``），所以执行内核**不能**把 ``function.outpath``
  覆盖成那个目录（覆盖了就会拿目录当文件路径写，直接报错）；内核还会把
  **真正的产物路径**（而不是目录）回传给 ``finished``；
- ``output_suffix``：默认输出目录名 = 源名 + 这个后缀；
- ``output_name``：给了就用**固定名**（如"拼图成品"），不再用后缀规则；
- ``drop_icon`` / ``drop_title`` / ``drop_hint``：共用大输入区
  （:class:`desktop.steps.source_zone.SourceZone`）的图标与两行文案；
  后两者留空时按 ``title`` 生成兜底文案。

⚠️ **文案字段按"界面上有哪几个地方要显示"逐个建，不合并**。同一步在流程条
和左侧导航里叫法确实不一样（流程条说的是**动作**「提取图片」，导航说的是
**东西**「图片提取」），硬合成一个名字就会改动其中一处界面。所以：

===============  ==========================================
字段              用在哪
===============  ==========================================
``title``         模块页头大标题（**不含**左侧导航，见 ``nav_title``）
``nav_title``     左侧导航条目的名字（空则用 ``title``）
``subtitle``      模块页头副标题
``nav_tooltip``   导航条目悬停提示
``stage_title``   流程步骤条上的名字（空则用 ``title``）
``short``         流程步骤条上的短名（空则用 ``stage_title``）
===============  ==========================================

**详情页侧**（``run_button_text`` / ``has_submit`` / ``control_width`` /
``preview_attr`` / ``panel_extra`` / ``history_skip`` / ``auto_fill_skip``）：
"这一步在任务流程详情页里长什么样"。⚠️ 这些**曾经散在页面的 if-else 里**
（``page._select_stage`` 按 stage 改按钮文案与区块显隐、``view.
_apply_control_width`` 按 stage 换宽度、``history._history_fill_keys``
按 stage 跳过不同键）——加一步就得改那几处 if，BPM 换顺序更是无从下手。
现在都是**声明**：页面只查表，不认哪个 step 是谁。

**流程侧**：

- ``role``：``"stage"`` = 默认流程主链上的一步；``"optional"`` = 流程条上的
  **可选节点**（拼版就是：``STAGES`` 里没有它，但它有自己的模块页）。
  见 :data:`FLOW_STAGES` / :data:`OPTIONAL_STEPS`；
- ``nav``：这一步**有没有独立的模块页**、要不要进左侧导航。``False`` 表示
  还没抽出来——壳层据此不过去建页面（``desktop.modules.MODULES`` 会把它
  过滤掉），免得出现"清单里有、页面不存在"；
- ``inputs`` / ``outputs``：**BPM 端口**——这一步消费/产出哪些产物
  （``pages`` 图片 / ``boxes`` 检测框 / ``pdf``）。⚠️ **已接线**（2026-10-03
  补完）：:mod:`desktop.steps.ports` 按这两个字段 + 它的连线表把步骤连起来，
  任务流程不再靠"约定目录布局"。**声明必须与事实一致**——端口模型靠它做
  依赖检查，写漏一个就等于给 BPM 一条假的边（``rembg`` 漏写 ``boxes`` 就是
  这样被 ``tests/selftests/flow/step_ports/`` 逮到的）。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `panel_class()` | 惰性取参数面板类（``None`` 表示这一步没有面板）。 |
| `suffixes() -> tuple[str, ...]` | 本步骤认的文件后缀（小写，含点）；从 ``file_filter`` 推导。 |
| `input_noun() -> str` | 输入物的中文称呼（"PDF" / "图片"），由 ``pick_label`` 派生，用于提示语。 |
| `accepts_path(path: Path \| str) -> bool` | 这个路径能不能当源：目录看 ``accepts_dir``，文件看后缀。 |
| `collect_files(paths) -> list[Path]` | 把一批路径展开成**文件清单**（给"要一批文件"的调用方，如拼图）。 |
| `listing(directory: Path \| str) -> list[Path]` | 目录里符合本步骤后缀的文件（**只看顶层**，与功能层 |
| `nested_listing(directory: Path \| str, max_depth: int=AUTO_DESCEND_DEPTH) -> list[Path]` | 在下面 1~``max_depth`` 层里找**装着本步骤文件的子目录**（广度优先）。 |
| `resolve_source(paths) -> tuple[Path \| None, str]` | 把用户给的一批路径**归一成"这一步的源"**（文件或目录）。 |
| `default_output(source: Path \| None) -> Path \| None` | 从源路径推出默认输出目录（源为空则返回 ``None``）。 |
| `accepts_files() -> bool` | 源可以是一批文件吗（多选 / 单选都算）。 |
| `needs_source_pdf() -> bool` | 这一步**直接吃一个 PDF 文件**吗（判据是端口声明 ``inputs``）。 |
| `run_text() -> str` | 执行按钮文案（``run_label`` 为空时回落到"开始 + 标题"）。 |
| `progress_unit() -> str` | 进度计量的单位（``progress_noun`` 为空时回落到 ``input_noun``）。 |
| `short_name() -> str` | 流程步骤条上的短名（``short`` 为空时用 ``stage_name()``）。 |
| `stage_name() -> str` | 流程步骤条上的名字（``stage_title`` 为空时用 ``title``）。 |
| `nav_tip() -> str` | 导航条目悬停提示（``nav_tooltip`` 为空时用 ``subtitle``）。 |
| `nav_name() -> str` | 左侧导航条目上的名字（``nav_title`` 为空时用 ``title``）。 |
| `disk_key() -> str` | ``singletask/`` 下这个独立功能的**目录名**（缓存/手改件的归属）。 |
| `drop_title_text() -> str` | 大输入区空态的标题（``drop_title`` 为空时兜底）。 |
| `drop_hint_text() -> str` | 大输入区空态的提示行（``drop_hint`` 为空时按能否选目录兜底）。 |
| `summary() -> str` | 一行可读描述（日志/自测用，别拿它做判断）。 |

##### `panel_class()`

惰性取参数面板类（``None`` 表示这一步没有面板）。

``panel`` 支持两种写法：

- ``"ExtractPanel"``：在 ``desktop.components.panels`` 里找（四个阶段
  面板都在那儿，是绝大多数情况）；
- ``"desktop.components.imposition:ImpositionPanel"``：**指定模块**再找
  ——拼版面板住在 ``desktop.components.imposition``，不在上面那个包里。

##### `suffixes() -> tuple[str, ...]`

本步骤认的文件后缀（小写，含点）；从 ``file_filter`` 推导。

⚠️ 故意**解析过滤串**而不是另写一份后缀表：两处一旦并存就一定会漂移
（用户看到的对话框按过滤串，拖拽判定却按另一份表）。

##### `collect_files(paths) -> list[Path]`

把一批路径展开成**文件清单**（给"要一批文件"的调用方，如拼图）。

与 :meth:`resolve_source` 的分工：那个把一堆路径收成**一个源**（文件
提取 / 去底色要的），这个把它们**摊平成一份清单**（拼图要的）。

- 文件：后缀对就留下；
- 目录：先取顶层的；顶层没有、但只有**一个**子目录装着 → 用那一层
  （同 :meth:`resolve_source` 的下钻理由：提取模块的产物是
  ``<输出根>/<PDF名>/images/``）；
- 结果去重并按**页序自然排序**（``utils.sort_utils.natural_sort_key``，
  与 taskdetail 拼版 / 打印同口径）：页号按数值（``2`` < ``10``），
  同页号 ``r`` 在 ``l`` 前，cover/menu 优先。拼版"前一页左半幅 +
  当前页右半幅"的配对规则依赖这个稳定顺序——**不能用字典序**，
  否则 ``page10`` 会排到 ``page2`` 前面、左右半幅配错对。

##### `listing(directory: Path | str) -> list[Path]`

目录里符合本步骤后缀的文件（**只看顶层**，与功能层
``collect_image_files`` / ``run_on_input_directory`` 同口径），
按**页序自然排序**（``utils.sort_utils.natural_sort_key``）。

⚠️ 顺序有真实消费方：singletask 各页左栏缩略图条
（``ThumbSourceMixin._listing``）与 ``source_images()`` 都直接用
本方法的顺序——**不能用字典序**，否则缩略图条出现
"1, 10, 11, 2…"（2026-10-11 用户报障）。

读不了（不存在/没权限）时返回空表——调用方据此给"这里没有可用文件"。

##### `nested_listing(directory: Path | str, max_depth: int=AUTO_DESCEND_DEPTH) -> list[Path]`

在下面 1~``max_depth`` 层里找**装着本步骤文件的子目录**（广度优先）。

命中一层就停在该层——找到更浅的就不再往下挖，避免把"某一层唯一"误判成
"最深处唯一"。返回的是目录清单（不是文件），调用方按数量决定怎么办。

##### `resolve_source(paths) -> tuple[Path | None, str]`

把用户给的一批路径**归一成"这一步的源"**（文件或目录）。

返回 ``(源, 说明)``：说明为空 = 顺利且无需交代；非空是一句给用户看的
话（可能是我替你选了哪一个，也可能是不接受的理由）。

规则（顺序即优先级）：

1. 混着文件夹进来时，只要 ``accepts_dir`` 就**取第一个文件夹当源**
   （拖一个文件夹进来是最自然的批量用法）；**不接受目录的步骤直接
   拒绝**（``accepts_dir=False``，如"PDF 只支持文件"的图片提取）——
   别在这里"从文件夹里挑出符合后缀的文件"替用户做主：挑到哪几个、
   为什么是这几个，用户在界面上看不见，而下一步的产物又依赖这个
   选择，错了要等到看结果时才发现；
2. 文件夹**顶层没有**本步骤能用的文件时，往下钻一~两层（见
   :meth:`nested_listing`）：恰好一个子目录装着 → 自动指向它并说明；
   多个 → 拒绝并让用户挑一个（混着处理会把不同书的页拼在一起）；
3. 单个文件 → 它自己；
4. 多个文件 → 它们的**共同父目录**（批量语义就是"处理这个目录"）；
   共同父目录不存在（跨盘）时退到第一个文件所在的目录；
5. 一件都不匹配 → ``(None, 理由)``。

##### `default_output(source: Path | None) -> Path | None`

从源路径推出默认输出目录（源为空则返回 ``None``）。

规则（与三个模块改造前的行为逐字一致，改动会让老用户找不到产物）：

- 固定名（``output_name``）优先，放在源的**同级目录**下；
- 否则：源是目录 → ``<父目录>/<目录名><后缀>``；
  源是文件 → ``<父目录>/<文件名去后缀><后缀>``。

##### `needs_source_pdf() -> bool`

这一步**直接吃一个 PDF 文件**吗（判据是端口声明 ``inputs``）。

⚠️ 别拿 ``input_noun()`` 判：它是给人看的称呼（"PDF" / "图片"），
而且四步里三步都写着"选择图片"——用称呼判会把去底色/PDF排版也算成
"需要源 PDF"，而它们吃的是**上游产出的页**，不是用户的文件。真正的
分界是端口：只有 ``extract`` 声明 ``inputs=("pdf",)``，其余都是
``("pages", …)``。

创建页用它判断"流程需不需要一个源 PDF"（用户 2026-10-06：没上传时
要提醒用户确认），见``CreateTaskPage._flow_needs_source_pdf``。

##### `progress_unit() -> str`

进度计量的单位（``progress_noun`` 为空时回落到 ``input_noun``）。

给 :class:`~desktop.components.progress_row.ProgressRow` 用；回落到
``input_noun`` 是为了"没显式声明也能说出个大概"，总比空着强。

##### `stage_name() -> str`

流程步骤条上的名字（``stage_title`` 为空时用 ``title``）。

⚠️ 与 ``title``（模块页头/导航）**有意分开**：见类 docstring 的文案表。

##### `nav_name() -> str`

左侧导航条目上的名字（``nav_title`` 为空时用 ``title``）。

⚠️ 与 ``title`` **有意分开**（同 :attr:`stage_title` 与 ``title`` 的
道理）：导航那一列是"这一步做什么"的**短标签**，页头是完整标题，
两处可以各说各的。用户 2026-10-03 就导航文案提过一轮（"图片提取"
→ "PDF/DjVu提取" 等），只改这里不会连带改掉页头与流程条。

##### `disk_key() -> str`

``singletask/`` 下这个独立功能的**目录名**（缓存/手改件的归属）。

⚠️ **不是** ``title`` 也不是 ``nav_title``：这两者都是会随文案需求改的
人类可读名字，而这里是**已经在磁盘上存在的路径**。``singletask/`` 里
已经躺着按旧标题建的目录（``去底色`` / ``图片提取`` / ``拼图`` /
``检测版框`` / ``生成 PDF``），其中 ``拼图/edited/`` 存着用户手改过
的版面图——标题一改，这些缓存与手改件就再也找不到了（表现是"我明明
改过版面，重新打开又变回原样"）。

所以这里锚在 ``key`` 上（步骤的唯一路由键，改名不会动它）。改动此值
等于换一整个独立功能目录，**必须**先做旧目录迁移。

---

## `desktop.steps.validate`

源码：[`desktop/steps/validate.py`](../../desktop/steps/validate.py)

流程**合法性校验**：保存前回答"这条流程能不能这么跑"。

对应 ``docs/tasks/bpm测试.md``：BPM 可以任意组合，但**并非所有组合都合法**
——不合法的流程要在**创建或编辑保存时**当场判出来、拒绝保存。

## 规则从哪来

用户 2026-10-06 列了 10 条合法组合（``docs/tasks/bpm测试.md``），归纳后
**原有硬规则只有两条**，其余组合都放行：

1. **流程里必须有可运行的步骤**。只有源PDF/网关/结束事件的图什么都跑不了
   ——详情页本来就拦"流程为空"，这里把同一道闸装到保存口上；
2. **「PDF排版」（``print``）如果在流程里，必须排在最后**。它是收尾动作，
   排在它后面的步骤产出没人消费（``print → 去底色`` 这种就是用户给的
   反例；「拼版」排在「PDF排版」之后同样被这条拦住）。

其余组合（``detect`` 打头、``rembg`` 不带 ``detect``、单步流程、
``detect/rembg/imposition`` 任意顺序）都是**合法**的——运行时有
:func:`desktop.steps.ports.stage_blocking_inputs` 按图判就绪、
入口图片回落 ``stages/input/``，这些"缺上游"的流程本来就跑得通，
不能拿保存校验把它们挡死。

2026-11-04 用户补充了四条**图结构**硬规则（任务 0021 暴露的孤立节点）：

3. **「开始节点」（源PDF）最多一个**——**0 个也合法**（见下）；
4. **不允许孤立节点**——每个节点都要能沿连线走到（无开始节点时按弱连通判）；
5. **不允许环形回路**；
6. **除 XOR 网关外，任何节点只能有一条输出连线**——多路分支只能用
   「是否拼版」那个排他网关（``exclusiveGateway``）。

⚠️ **「必须有开始节点」已于 2026-11-15 取消**（用户口径）：开始/结束圈只是
**图示标注**，不是运行前提——"任何一个任务节点（方框）都可以作为开始节点，
也可以作为结束节点"。图上没有入线的第一个步骤就是入口
（:func:`desktop.steps.ports.flow_entry_node` 按"沿图往回没有 ``pages`` 产出方"
判），没有出线的最后一步就是收尾；运行时本来就靠
:func:`desktop.steps.ports.stage_blocking_inputs` 的"入口回落
``stages/input/``"接住这种流程。所以删掉「源PDF」圆圈**不该拦保存**。
仍然拦的是**两个及以上**开始事件——那才是图上说不清有几处入口的坏图。

2026-11-18 用户补充**聚合任务**专用规则（:func:`validate_flow` 的
``aggregate_start`` 参数；普通任务不传、不受影响）：

7. **聚合流程必须以起始节点作为第一个任务节点**。聚合任务的输入是各成员
   产物汇集进「聚合输入」的（:mod:`desktop.services.aggregate_ingest`），
   汇集数据只对起始节点那一格有效——用户编辑流程图时把别的步骤挪到它
   前面，「聚合输入」的产物就喂给了错误的步骤。所以创建面板提交、流程页
   保存时都要按**当前起始节点**校验：拓扑序里第一个可执行阶段必须等于它。

## 错误与警告分两档

- **errors**（拒绝保存）：上面 2 条原有规则 + 3 类图结构规则（多开始节点、
  孤立节点、环形回路、多输出）；
- **warnings**（提示但不拦）：``extract`` 不在第一位、有 ``extract`` 却没有
  「源PDF」入口节点、图上有未接入运行的节点。这些**跑得通**，只是与习惯
  不符——拦下来会把合法操作堵死（与状态机"缺上游只提示不硬拦"同一条纪律）。

  ⚠️ 图结构规则已经是硬错误，上面"未接入运行的节点"只在节点**确实连着**
  但名字认不出阶段时才有意义（孤立节点会先在结构校验里被拒绝）。

  ⚠️ **"同一阶段画了多个节点"这条警告已于 2026-10-17 删除**：B 方案后同类型
  步骤（图片拼版 / 检测版框 / 图片去底色 / PDF排版）可以放**多个节点**，
  它们彼此独立（各自参数、各自产物落点，见 ``docs/tasks/bpm.md``）——运行时
  按 ``node_id`` 寻址、**不再折叠成一遍**。留着这条警告等于把用户明确要的
  能力说成"有问题"。

  ⚠️ **"有「拼版」却没有判断节点"这条警告已于 2026-10-08 删除**：网关依附
  「图片拼版」（用户："其实根本就没有判断这个组件，只有「是否拼版」这个特殊
  的判断组件"），界面上的"添加判断"入口也已撤掉——留着它等于让用户去做一件
  界面上做不到的事。见 :func:`desktop.steps.ports.orphaned_gateway_ids`。

⚠️ 本模块**纯逻辑、不 import Qt**（与 ports/scheduler 同一约束）。

### `class FlowValidation`

一次校验的结果：``errors`` 拒绝保存，``warnings`` 只提示。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `ok() -> bool` | 没有硬错误（有警告也算合法）。 |

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `validate_flow(diagram: FlowDiagram \| None, aggregate_start: str='') -> FlowValidation` | 校验一张流程图；返回 :class:`FlowValidation`。 |

#### `validate_flow(diagram: FlowDiagram | None, aggregate_start: str='') -> FlowValidation`

校验一张流程图；返回 :class:`FlowValidation`。

:param aggregate_start: **聚合任务**的起始节点（stage key）。给了就追加
    硬规则 ⑦：拓扑序第一个可执行阶段必须等于它（聚合流程必须以起始
    节点打头，见模块 docstring）。普通任务不传——规则不生效。

⚠️ 判"顺序"用的是 :meth:`FlowDiagram.stage_order`（拓扑序）——与状态机
同一份答案，别在这里另写一份顺序推导。网关/事件/认不出阶段的节点都不
进拓扑序，天然不参与校验（结束事件常叫「生成PDF」，但它不是 ``print``，
见 ``bpmn_diagram.load`` 的说明）。

---

## `desktop.store.annotations`

源码：[`desktop/store/annotations.py`](../../desktop/store/annotations.py)

页面标注数据：boxes.json（检测框）与 sizes.json（页面图片原始尺寸）。

坐标均为原始图片像素坐标 [x1, y1, x2, y2]，按阅读顺序存 [左框, 右框]。
image_key 取页面文件名去后缀（stem）——检测/去底直接以 extract 目录为
输入，不再物化副本，故同一 stem 恒指向同一页。

## 唯一写者：``_DocCache``

本模块所有 boxes/sizes 的读**与写**都必须经过 :func:`_doc_for` 取到的那个
:class:`_DocCache`（进程内按路径共享一份）。理由有两条：

1. **写更少**：以前每次攒批落盘都是"整份读 + 解析 + 序列化 + 写"；1000+ 页时
   单次就是几十毫秒的主线程阻塞。改成内存持有后，落盘只剩"序列化 + 写"。
2. **不互相覆盖**：单页写（拖框/缩放，``save_detect_boxes``）与批量写
   （``save_detect_boxes_batch``）以前各读各的一份快照，交错时后写的那次会把
   前一次的结果悄悄抹掉。同一条路径只有一个内存文档、一个写者，这个问题就不
   存在了。

### 模块常量

| 名称 | 值 |
| --- | --- |
| MANUAL_FORM_REFRESH_IOU | `0.9` |

### `class AnnotationMixin`

boxes.json / sizes.json 读写。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `boxes_path(task_id: str, node_id: str \| None=None, primary_id: str \| None=None) -> Path` | 检测框存储文件（主节点：``state/boxes.json``）。 |
| `detect_boxes_entry(task_id: str, image_key: str, node_id: str \| None=None, primary_id: str \| None=None) -> tuple[list, str] \| None` | 返回 (boxes, origin)；无记录时返回 None。origin: 'auto' \| 'manual'。 |
| `boxes_entry_at(path: Path \| None, image_key: str) -> tuple[list, str] \| None` | 读**指定文件**里某页的 ``(boxes, origin)``；文件为空/无该页返回 None。 |
| `detect_boxes_all(task_id: str, node_id: str \| None=None, primary_id: str \| None=None) -> dict[str, tuple[list, str]]` | 整份 boxes.json：``image_key → (boxes, origin)``，**一次读盘**。 |
| `boxes_all_at(path: Path \| None) -> dict[str, tuple[list, str]]` | 读**指定文件**的全部 ``image_key → (boxes, origin)``（一次读盘）。 |
| `boxes_raw_at(path: Path \| None) -> dict` | 读**指定文件**的**原始条目表** ``{image_key: entry}``（不裁剪字段）。 |
| `save_detect_boxes(task_id: str, image_key: str, boxes: list, origin: str='auto', node_id: str \| None=None, primary_id: str \| None=None) -> None` | 写入某页的检测框及其来源标记（auto=自动检测，manual=人工编辑）。 |
| `box_side_at(path: Path \| None, image_key: str) -> str \| None` | 读**指定文件**里某页的人工左右指定（``"left"``/``"right"``/None）。 |
| `box_sides_all_at(path: Path \| None) -> dict[str, str]` | 整份文件的 ``image_key → side``（一次读盘，只含有显式指定的页）。 |
| `set_box_side_override(task_id: str, image_key: str, side: str \| None, node_id: str \| None=None, primary_id: str \| None=None) -> None` | 写入/清除某页的人工左右指定（``None``＝清除，退回"半幅"）。 |
| `detect_plans_all_at(path: Path \| None) -> dict[str, dict]` | 整份文件的 ``image_key → plan``（一次读盘，只含有提交计划的页）。 |
| `save_detect_plans(task_id: str, plans: dict[str, dict], node_id: str \| None=None, primary_id: str \| None=None) -> None` | 批量写入提交计划（**一次读改写**，与检测框同一位写者）。 |
| `save_detect_boxes_batch(task_id: str, entries: dict[str, list], node_id: str \| None=None, primary_id: str \| None=None, extra: dict[str, dict] \| None=None) -> None` | 批量写入某阶段的检测框（origin=auto）：**一次读改写**。 |
| `save_image_sizes_batch(task_id: str, entries: dict[str, tuple[int, int]], node_id: str \| None=None, primary_id: str \| None=None) -> None` | 批量写入页面原始尺寸：一次读改写（理由同 save_detect_boxes_batch）。 |
| `sizes_path(task_id: str, node_id: str \| None=None, primary_id: str \| None=None) -> Path` | 页面原始尺寸文件：主节点是 ``state/sizes.json``，副本是 |
| `save_image_size(task_id: str, image_key: str, width: int, height: int, node_id: str \| None=None, primary_id: str \| None=None) -> None` | 记录某页图片的原始像素尺寸，作为框坐标与预览映射的坐标系基准。 |
| `image_size(task_id: str, image_key: str, node_id: str \| None=None, primary_id: str \| None=None) -> tuple[int, int] \| None` | 返回某页原始像素尺寸 (width, height)；无记录时返回 None。 |
| `image_sizes_all(task_id: str, node_id: str \| None=None, primary_id: str \| None=None) -> dict[str, tuple[int, int]]` | 整份 ``sizes.json``：``image_key → (width, height)``，**一次读盘**。 |

##### `boxes_path(task_id: str, node_id: str | None=None, primary_id: str | None=None) -> Path`

检测框存储文件（主节点：``state/boxes.json``）。

⚠️ 走 ``artifact("detect", "boxes")``，不写死文件名：落点的唯一真源是
:data:`desktop.steps.ports.STAGE_LOCATIONS`。此前这里是**第二份真源**
（``task_dir / "boxes.json"``），两处碰巧一致，改表不会同步、也永远
不会报错——这类"双真源"是下一次数据事故的标准配方。

⚠️ **按节点隔离**（B 方案，2026-10-17）：同一步骤可以有多个节点，
副本节点的检测框落在 ``state/boxes~<节点>.json``。不隔离两个后果都很硬：
①第二个「检测版框」节点的框会**覆盖**第一个的（同页名直接串味）；
②消费者（「图片去底色」）永远只读得到主节点那份，副本节点等于白跑。

##### `boxes_entry_at(path: Path | None, image_key: str) -> tuple[list, str] | None`

读**指定文件**里某页的 ``(boxes, origin)``；文件为空/无该页返回 None。

⚠️ 为什么需要"按路径读"这一版（B 方案）：消费方的框来自**图上喂它的
那个节点**（``store.node_input(node, "boxes")`` 解析出的路径），而不是
"本阶段的 boxes"——同一步骤多个节点时这两者不是同一个文件。

##### `detect_boxes_all(task_id: str, node_id: str | None=None, primary_id: str | None=None) -> dict[str, tuple[list, str]]`

整份 boxes.json：``image_key → (boxes, origin)``，**一次读盘**。

逐页统计（第二步右侧的检测结果统计）要遍历全部页面，若逐页调
`detect_boxes_entry` 就是「读整个文件」× 页数；这里一次读完。

##### `boxes_all_at(path: Path | None) -> dict[str, tuple[list, str]]`

读**指定文件**的全部 ``image_key → (boxes, origin)``（一次读盘）。

与 :meth:`boxes_entry_at` 同一理由：消费方要读的是"上游那个节点"的
框文件，路径由连线解析而来。

##### `boxes_raw_at(path: Path | None) -> dict`

读**指定文件**的**原始条目表** ``{image_key: entry}``（不裁剪字段）。

⚠️ 与 :meth:`boxes_all_at` 的分工：那个只出 ``(boxes, origin)`` 两字段，
供界面消费；这里的原始条目表必须把调用方额外写入的字段原样带出。

返回值**就是内存里那份 dict**：调用方只读，别原地改（要写走
:meth:`save_detect_boxes_batch` 等）。

##### `save_detect_boxes(task_id: str, image_key: str, boxes: list, origin: str='auto', node_id: str | None=None, primary_id: str | None=None) -> None`

写入某页的检测框及其来源标记（auto=自动检测，manual=人工编辑）。

⚠️ **保留**该页已有的 ``side``（用户在半幅页上指定的左右，见
:meth:`set_box_side_override`）：拖框/缩放走的是这条路径，
顺手把用户刚指定的左右清掉，等于"一拖就丢设定"。

##### `box_side_at(path: Path | None, image_key: str) -> str | None`

读**指定文件**里某页的人工左右指定（``"left"``/``"right"``/None）。

⚠️ 这是**用户显式声明**，不是按位置算出来的左右（那由
``box_geometry.half_sides`` 现算）。只有「半幅」页需要它：那种框横跨
整页、中心压在中线上，位置判定没有意义。

##### `set_box_side_override(task_id: str, image_key: str, side: str | None, node_id: str | None=None, primary_id: str | None=None) -> None`

写入/清除某页的人工左右指定（``None``＝清除，退回"半幅"）。

⚠️ 独立成一个方法而不是给 ``save_detect_boxes`` 加参数：那条路是
"拖框/缩放"的高频路径，**不该**顺带改这个语义位。只有用户明确点了
「左框/右框」才动它。

##### `detect_plans_all_at(path: Path | None) -> dict[str, dict]`

整份文件的 ``image_key → plan``（一次读盘，只含有提交计划的页）。

``plan`` 由「提交本次任务」写入，描述**归一化之后每张产物**的身份::

    {"page_class": "harfcontent-left",   # 归一化**前**的检测形态
     "outputs": [{"label": "0007",       # 产物名（无扩展名）
                  "role": "half-unsided",
                  "placeholder": false}]}

⚠️ 拼版按 ``outputs[].role`` 认图：``half-unsided`` 的产物名没有
``-l``/``-r``，只看文件名会把它误当整幅。没有计划的页（旧任务 /
「检测版框」还没提交过）不出现，调用方自然回落到文件名规则。

##### `save_detect_plans(task_id: str, plans: dict[str, dict], node_id: str | None=None, primary_id: str | None=None) -> None`

批量写入提交计划（**一次读改写**，与检测框同一位写者）。

只挂在**已有条目**上：没有框记录、也没被检测过的页不凭空造一条
``boxes=[]``（那会让统计把"没检测过"当成"检测为空页"）。

##### `save_detect_boxes_batch(task_id: str, entries: dict[str, list], node_id: str | None=None, primary_id: str | None=None, extra: dict[str, dict] | None=None) -> None`

批量写入某阶段的检测框（origin=auto）：**一次读改写**。

⚠️ 为什么必须攒批：detect 跑 320 页时逐页 `save_detect_boxes` 是
「读整个 boxes.json + 改写」× 页数，实测 320 页累计 **1.8 秒**主线程
阻塞（2400 页的书记忆里是 47.5s，见
``.workbuddy/perf/2026-09-23-sqlite-vs-json.md``）；攒批后一次落盘
~0.02s。人工框（origin=manual）在这里跳过，不被自动结果覆盖——
与单条版同一条规矩，但只读一次文件。

``extra``（可选）：``{image_key: {额外字段}}``，合并进对应条目。

⚠️ **空结果也写**：重跑检测把某一页从"有框"变成"无框"时，必须用空
``boxes`` 覆盖旧条目，否则磁盘上留着上一次的框，界面和下游都会以为
那页还有内容。人工框仍然优先（见上面的跳过规则）。

##### `sizes_path(task_id: str, node_id: str | None=None, primary_id: str | None=None) -> Path`

页面原始尺寸文件：主节点是 ``state/sizes.json``，副本是
``state/sizes~<节点>.json``。

⚠️ 尺寸是**框坐标与预览映射的坐标系基准**（``boxes.json`` 里的像素
坐标按它缩放）。同一步骤多个节点若产出的页图尺寸不同（例如两个
「图片提取」节点用了不同 zoom/dpi），共用一份基准就会把副本节点的框
按主节点的比例缩放——框画错位。所以副本节点另存一份。

⚠️ 但尺寸是**跨步骤共享**的（检测/去底色读的就是提取阶段写下的页尺寸），
别的阶段的 owner 不该让本步骤回退到空副本。

##### `image_size(task_id: str, image_key: str, node_id: str | None=None, primary_id: str | None=None) -> tuple[int, int] | None`

返回某页原始像素尺寸 (width, height)；无记录时返回 None。

⚠️ 副本节点的记录**缺失时回落共享那份** ``sizes.json``：老任务、以及
"两个提取节点其实是同一份 PDF 同一套参数"这种常见情形，那边本来就有
正确记录，回落比"读不到尺寸 ⇒ 框不缩放"更接近用户预期。

⚠️ **逐页调用会整份读盘**。要遍历全部页面时改用
:meth:`image_sizes_all`（一次读盘），否则 320 页就是 320 次全量解析。

##### `image_sizes_all(task_id: str, node_id: str | None=None, primary_id: str | None=None) -> dict[str, tuple[int, int]]`

整份 ``sizes.json``：``image_key → (width, height)``，**一次读盘**。

遍历全部页面时用它，别逐页调 :meth:`image_size`——那个每次都会把整份
文件读一遍，页数一多就是 O(n²) 重复解析（与 ``save_detect_boxes_batch``
的批量理由是同一个）。

⚠️ 与 :meth:`image_size` 同样**不回落**副本节点到主节点那份：那属于
单页语义的兜底，批量场景下由调用方自己按需合并，免得把两套坐标系
悄悄混在一起。

---

## `desktop.store.drafts`

源码：[`desktop/store/drafts.py`](../../desktop/store/drafts.py)

参数暂存（``drafts/<阶段>.json``）：用户改过、但**还没执行**的阶段参数。

为什么需要它：进入某个阶段时表单按「最近一次执行参数」回填（见
``desktop/pages/taskdetail/history.py``），用户改完参数却没执行就切阶段 /
切任务 / 关程序，改动全部丢失——再回来看到的还是上一次执行的值，等于白调。

存什么：``get_args()`` 的结果（已归一化：边距是列表、颜色是 "r,g,b"、
跳过页是列表…）。读取方是同一个面板的 ``apply_args()``，所以"存—取"天然
按同一套键名对称，不需要第二份字段表。

- 与 ``pages.json``/``print.json`` 一样是任务目录下的 JSON，删除任务即清掉；
- 系统管理字段（input/output/workers/clean…）不入暂存，与历史回填的跳过
  清单一致；
- 参数非法时调用方**不写**（见 ``save_draft`` 的返回值），保留上一份有效暂存。

### `class DraftMixin`

``drafts/<阶段>.json`` 的读写。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `drafts_dir(task_id: str) -> Path` | 暂存目录：``tasks/<任务号>/drafts``。 |
| `draft_path(task_id: str, stage: str, node_id: str \| None=None, primary_id: str \| None=None) -> Path` | 某阶段（某节点）的暂存文件。 |
| `load_draft(task_id: str, stage: str, node_id: str \| None=None, primary_id: str \| None=None) -> dict \| None` | 读取暂存参数；没有/格式不对返回 None。 |
| `save_draft(task_id: str, stage: str, params: dict, node_id: str \| None=None, primary_id: str \| None=None) -> bool` | 写入暂存参数，返回是否真的写了。 |
| `clear_draft(task_id: str, stage: str, node_id: str \| None=None, primary_id: str \| None=None) -> None` | 删除某阶段（某节点）的暂存（用户点「恢复默认配置」并执行后想彻底归零时用）。 |

##### `draft_path(task_id: str, stage: str, node_id: str | None=None, primary_id: str | None=None) -> Path`

某阶段（某节点）的暂存文件。

- **主节点 / 不给节点** ⇒ ``drafts/<阶段>.json``（与改造前逐字节相同）；
- **副本节点** ⇒ ``drafts/<阶段>~<节点>.json``。

为什么要按节点分文件（B 方案，2026-10-17）：同一步骤可以有多个节点
（图片拼版 / 检测版框 / 图片去底色 / PDF排版），它们**各自独立**——
共用一份暂存的话，切到第二个节点就会看到第一个节点改了一半的参数，
在 B 上点执行却按 A 的参数跑。

##### `save_draft(task_id: str, stage: str, params: dict, node_id: str | None=None, primary_id: str | None=None) -> bool`

写入暂存参数，返回是否真的写了。

任务目录已删除时跳过（与 ``save_pages`` 同规矩：不把已删任务重新
创建出来）；``params`` 为空则视为"没有可暂存的内容"，返回 False。

---

## `desktop.store.imposition`

源码：[`desktop/store/imposition.py`](../../desktop/store/imposition.py)

图片拼版文档（``drafts/imposition.json``）：选择态 + 逐页拼版版面。

为什么放在 ``drafts/`` 而不是任务根目录：这个文件从「图片拼版」占位节点
时代就在那里（当时只有 ``{"enabled": bool}``），换位置会让老任务的选择态
凭空丢失。现在扩成一句话能读完的形状：

    {
      "enabled": true,                      # 是否把拼版接进流程（第四步取图开关）
      "pages": [                            # 拼版清单，列表顺序即产出页序
        {
          "items": [                        # 恒 2 项：0=右槽（序号在前），1=左槽
            {"file": "...", "rect": [x, y, w, h], "rotation": 0.0},
            {"file": "...", "rect": [x, y, w, h], "rotation": 0.0}
          ]
        }
      ]
    }

``rect`` 的单位是**源图像素**（左上原点、x 向右、y 向下）。``rotation`` 是
**顺时针角度**（与 Qt ``QPainter.rotate`` 同向；PIL 侧取负）。

⚠️ **没有 ``sheet``**（用户 2026-09-30：「拼版不需要设置纸张，只需要背景是
白色的就行，后续提交的时候根据图片的四个区域合并出一张图片」）：早期版本存过
``"sheet": [w, h]``，现在读进来**直接忽略**——版面完全以两张图为准，产出图按
所有图的外接框紧裁（``services.imposition.page_bounds``）。

形状校验与合成规则都在 ``desktop.services.imposition``（**唯一实现处**）——
这里只负责「按任务目录读写这份 JSON」，读出来的东西一律过一遍
``normalize_doc``，调用点不用判空、不用自己验字段。

⚠️ 只做「读—写」，不碰 Qt。

### `class ImpositionMixin`

``drafts/imposition.json`` 的读写。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `imposition_doc_path(task_id: str, node_id: str \| None=None, primary_id: str \| None=None) -> Path` | 拼版文档：主节点是 ``drafts/imposition.json``，副本是 |
| `load_imposition_doc(task_id: str, node_id: str \| None=None, primary_id: str \| None=None) -> dict` | 读拼版文档（缺失/损坏一律回落成空文档，调用点不用判空）。 |
| `imposition_enabled(task_id: str) -> bool` | 这个任务**是否启用了拼版**（只有 ``enabled``，不看有没有拼版页）。 |
| `save_imposition_doc(task_id: str, doc: dict, node_id: str \| None=None, primary_id: str \| None=None) -> bool` | 写拼版文档，返回是否真的写了。 |

##### `imposition_doc_path(task_id: str, node_id: str | None=None, primary_id: str | None=None) -> Path`

拼版文档：主节点是 ``drafts/imposition.json``，副本是
``drafts/imposition~<节点>.json``（B 方案，2026-10-17）。

⚠️ **版面按节点分**：文档里存的是"哪两张图拼成一页、各自什么位置"，
是**这一步的用户意图**。两个「图片拼版」节点共用一份，改一个的版面
另一个跟着变——而且会拿 A 的版面去合成 B 的成品页。

⚠️ ``enabled``（"在流程中启用图片拼版"）**仍读共享那份**
（见 :meth:`step_enabled`）：它是**流程级**条件（状态机的 ``imposition``
标志没有节点上下文），不是某个节点自己的开关。

##### `imposition_enabled(task_id: str) -> bool`

这个任务**是否启用了拼版**（只有 ``enabled``，不看有没有拼版页）。

给**任务列表**用：列表要回答"这条任务有几个节点"，而拼版是个可选
节点——详情页勾了「在流程中启用图片拼版」才把它算进流程（用户 2026-10-03
口径："节点到底有几个需要根据详情决定"）。所以判据是**勾没勾**，
不是"生不生效"（生效还要至少一页，那是 ``imposition_active`` 的口径）。

⚠️ 这里**只读 enabled 一个键**，不走 ``load_imposition_doc``：那份文档
逐页带 rect/rotation，200 页的书能有几百 KB，列表页每个任务都要读一次，
没必要把整份版面都反序列化。缺文件/坏文件一律当"没启用"。
⚠️ 实现走通用的 :meth:`step_enabled`（同一文件、同一键）——拼版开关
只是"可选步骤开关"的第一个实例，别再为第二个起一份读法。

##### `save_imposition_doc(task_id: str, doc: dict, node_id: str | None=None, primary_id: str | None=None) -> bool`

写拼版文档，返回是否真的写了。

任务目录已删除时跳过（与 ``save_pages`` 同规矩：不把已删任务重新
创建出来）。

---

## `desktop.store.json_io`

源码：[`desktop/store/json_io.py`](../../desktop/store/json_io.py)

JSON 持久化的原子读写工具。

任务状态全部存在 JSON 文件里，一旦写入过程中进程崩溃/断电，直接
``write_text`` 会留下半截文件；而读取侧把解析失败当作"没有数据"，
结果是全部任务或执行历史静默消失。因此统一改为：

1. 写入同目录的临时文件，``fsync`` 落盘后 ``os.replace`` 原子替换；
2. 读取失败时不返回空值，而是把损坏文件改名成 ``*.corrupt-<时间>``
   保留现场，再返回默认值——避免用户"数据被悄悄清空"。

### 模块常量

| 名称 | 值 |
| --- | --- |
| _SUFFIX | `".tmp"` |
| OWNER_SUFFIX | `".owner"` |

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `owner_path(path: Path) -> Path` | 某数据文件的归属标记路径（``boxes.json`` → ``boxes.json.owner``）。 |
| `read_owner(path: Path) -> str \| None` | 读归属节点 id；没有标记（旧任务 / 任务级文件）返回 ``None``。 |
| `write_owner(path: Path, node_id: str \| None) -> None` | 记录该文件属于哪个节点；``node_id`` 为空则不动（旧调用方零行为）。 |
| `owns(path: Path, node_id: str \| None) -> bool` | 该文件是否属于 ``node_id``：无标记（旧数据）或标记一致 ⇒ True。 |
| `resolve_scoped_path(path: Path, node_id: str \| None) -> Path` | 主名文件已被**别的节点**占用时，退回本节点自己的 ``~<节点>`` 文件。 |
| `resolve_shared_scoped_path(path: Path, node_id: str \| None, stage_of: Callable[[str], str \| None]) -> Path` | **跨步骤共享**文件（``pages.json``/``sizes.json``）的按节点落点。 |
| `read_json(path: Path, default)` | 读取 JSON；文件不存在返回 default，损坏则备份后返回 default。 |
| `write_json(path: Path, data, indent: int=1) -> None` | 原子写 JSON（临时文件 + fsync + os.replace）。 |

#### `write_owner(path: Path, node_id: str | None) -> None`

记录该文件属于哪个节点；``node_id`` 为空则不动（旧调用方零行为）。

⚠️ 标记是**元数据**，写失败不该拖垮数据本身（磁盘满/权限异常时数据已
原子落盘，标记缺了只会退回旧的"信任主名"行为）。

#### `resolve_scoped_path(path: Path, node_id: str | None) -> Path`

主名文件已被**别的节点**占用时，退回本节点自己的 ``~<节点>`` 文件。

⚠️ 只对**主名**（文件名不含 ``~``）判断：副本文件天然属于它自己。
⚠️ 无标记 = 旧任务 ⇒ 原样使用（零迁移）；标记一致 ⇒ 原样使用。

#### `resolve_shared_scoped_path(path: Path, node_id: str | None, stage_of: Callable[[str], str | None]) -> Path`

**跨步骤共享**文件（``pages.json``/``sizes.json``）的按节点落点。

与 :func:`resolve_scoped_path` 的唯一区别：主名文件被**别的阶段**的节点占用时
仍用主名文件。``pages.json`` 是"每任务一份"的页集合，提取/检测/去底色各步骤
都要读写同一份；按 owner 回退会让每个步骤各读各的 ``pages~<节点>.json`` 陈旧
副本（用户 2026-11-03 报"去底色只显示 2 张""第二步只有 1 页"）。

``stage_of(node_id)`` 由宿主（``TaskStore.node_stage_of``）提供；旧主人已不在
图里（返回 ``None``）时按"不继承"处理，保留原归属标记的保护语义。

#### `read_json(path: Path, default)`

读取 JSON；文件不存在返回 default，损坏则备份后返回 default。

⚠️ 「损坏」有两种，必须一起兜住：**语法坏了**（`JSONDecodeError`）与
**不是合法 UTF-8**（`UnicodeDecodeError`，外部编辑器/磁盘损坏/异构工具写坏
都能造成）。后者是 `ValueError` 的子类、**不是** `OSError`，早期实现只 try
`OSError` + `JSONDecodeError`，于是它会一路穿透到调用它的 Qt 槽里——在事件
处理中抛异常比"备份后返回默认值"糟糕得多。

#### `write_json(path: Path, data, indent: int=1) -> None`

原子写 JSON（临时文件 + fsync + os.replace）。

父目录不存在时直接放弃写入并返回 False 语义——任务目录被删除后
仍在跑的子进程回调不应该把目录重新创建出来。

---

## `desktop.store.pages`

源码：[`desktop/store/pages.py`](../../desktop/store/pages.py)

页面清单（pages.json）：当前任务参与处理的页集合。

### `class PageManifestMixin`

pages.json 的读写与按阶段输出目录重建。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `pages_path(task_id: str, node_id: str \| None=None, primary_id: str \| None=None) -> Path` | 页面清单文件：主节点是任务目录下的 ``pages.json``，副本是 |
| `load_pages(task_id: str, node_id: str \| None=None, primary_id: str \| None=None) -> list[dict]` | 读取页面清单；文件缺失或格式异常时返回空列表。 |
| `save_pages(task_id: str, pages: list[dict], node_id: str \| None=None, primary_id: str \| None=None) -> None` | 写回页面清单；任务目录已删除时跳过（不重建目录）。 |
| `refresh_pages_from_dir(task_id: str, directory: Path, node_id: str \| None=None, primary_id: str \| None=None) -> list[dict]` | 用某阶段输出目录重建页面清单（大任务当前的页集合）。 |
| `print_pages_path(task_id: str, node_id: str \| None=None, primary_id: str \| None=None) -> Path` | 待打印列表文件：主节点是 ``print.json``，副本是 ``print~<节点>.json``。 |
| `load_print_doc(task_id: str, node_id: str \| None=None, primary_id: str \| None=None) -> dict \| None` | 读取 print.json 全文（含 pages）；缺失或非字典时返回 None。 |
| `save_print_doc(task_id: str, doc: dict, node_id: str \| None=None, primary_id: str \| None=None) -> None` | 写回 print.json；任务目录已被删除时静默跳过（不重建目录）。 |
| `load_print_pages(task_id: str, node_id: str \| None=None, primary_id: str \| None=None) -> list[dict]` | 只取 print.json 的 pages 列表；无文档时返回空列表。 |
| `save_print_pages(task_id: str, entries: list[dict], node_id: str \| None=None, primary_id: str \| None=None) -> None` | 只替换 print.json 的 pages 字段，保留其它配置。 |

##### `pages_path(task_id: str, node_id: str | None=None, primary_id: str | None=None) -> Path`

页面清单文件：主节点是任务目录下的 ``pages.json``，副本是
``pages~<节点>.json``（B 方案，2026-10-17）。

⚠️ **仍是"每任务一份"**（不是每步一份），理由：
- 清单是"**这个任务参与处理哪几页**"的用户意图（删页/插页/重排）；
  按步骤分文件会让"在第二步删掉的页"在第三/四步**复活**——那些步骤
  会把目录里的文件重新列出来（用户会以为删除没生效）；
- 第四步的 ``print.json``、拼版的版面文档本来就各自独立，清单只服务
  「提取 / 检测 / 去底色」这几步的页条。

步骤之间"清单跟着输入走"由 ``manifest._sync_manifest_to_input`` 负责：
上游产物换了（拼版刚出成品、换节点）就按**本步的输入目录**重建。

副本节点（同一步骤的第二个及之后节点）仍然各存一份——那是**同一屏**
的两个节点，共用一份会互相覆盖。

##### `print_pages_path(task_id: str, node_id: str | None=None, primary_id: str | None=None) -> Path`

待打印列表文件：主节点是 ``print.json``，副本是 ``print~<节点>.json``。

⚠️ **清单按节点分**（B 方案）：``print.json`` 存的是"待打印图 + 页序 +
逐页版面 rect"，是**这一步的用户意图**。两个「PDF排版」节点共用一份，
切到第二个节点会看到第一个节点的页序与版面——而且在 B 上"生成 PDF"
会用 A 的排版出图。

---

## `desktop.store.runs`

源码：[`desktop/store/runs.py`](../../desktop/store/runs.py)

阶段运行历史（runs.json）：每个阶段保留最近多次执行的记录，最新在前。

结构：{stage: [record, ...]}
record: {run_id, status, parameters, done, total, started_at, finished_at,
         output_path, error}
历史记录既用于页面状态渲染（最新一条），也作为阶段面板的历史配置选项。
``error`` 只在失败时写：worker 起不来的那类失败（0 条事件、0.2 秒退出）
以前在记录里只有 ``done=0 total=0``，事后完全没法查。

### 模块常量

| 名称 | 值 |
| --- | --- |
| MAX_RUN_HISTORY | `20` |

### `class RunMixin`

runs.json 读写。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `runs_path(task_id: str) -> Path` | 运行历史文件：任务目录下的 runs.json。 |
| `create_stage_run(task_id: str, stage: str, parameters: dict, resume: bool=False, node_id: str \| None=None) -> str` | 登记一次新的阶段执行并返回 run_id。 |
| `set_progress(task_id: str, run_id: str, done: int, total: int) -> None` | 按 run_id 更新 done/total；run_id 不在任何阶段时静默忽略。 |
| `finish_stage(task_id: str, run_id: str, status: str, output_path: str \| None=None, progress: tuple[int, int] \| None=None, error: str \| None=None) -> None` | 结束某次运行：写入 status/finished_at/output_path（可选 error）。 |
| `list_stage_runs(task_id: str, stage: str) -> list[dict]` | 某阶段的历史执行记录，最新在前。 |
| `list_node_runs(task_id: str, node_id: str, stage: str \| None=None) -> list[dict]` | 某**节点实例**的历史执行记录（最新在前）。 |
| `node_states(task_id: str) -> dict[str, dict]` | 每个**节点实例**最近一次运行的状态与进度（B 方案，步骤条渲染用）。 |
| `all_stage_runs(task_id: str) -> dict[str, list[dict]]` | 整份运行历史（**一次读盘**），键为阶段名、值为最新在前的记录列表。 |
| `clear_synthetic_aggregate_runs(task_id: str) -> list[str]` | 删掉本任务**所有**「聚合汇集」合成的 runs 记录，返回被清的 |
| `flow_stages(task_id: str) -> set[str]` | 本任务流程里**真实存在**的运行阶段集合（按界面格摊开）。 |
| `stage_states(task_id: str) -> dict[str, dict]` | 每个阶段最近一次运行的状态与进度（页面步骤条渲染用）。 |
| `completed_aggregate_stages(task_id: str) -> list[str]` | 这个任务**已经完成**、可作聚合成员节点的阶段清单（按拓扑序）。 |

##### `create_stage_run(task_id: str, stage: str, parameters: dict, resume: bool=False, node_id: str | None=None) -> str`

登记一次新的阶段执行并返回 run_id。

新记录插在该阶段历史最前，初始状态 running、进度 0/0；每阶段只保留
最近 MAX_RUN_HISTORY 条。resume 标记本次是否为续跑。

``node_id`` 记下这次执行是**哪个节点实例**跑的（B 方案，2026-10-17）：
同一步骤可以有多个节点，它们各有自己的状态与进度。``None`` 表示"没有
节点信息"的旧记录/非节点调用方——读侧按该阶段的主节点归属。

##### `finish_stage(task_id: str, run_id: str, status: str, output_path: str | None=None, progress: tuple[int, int] | None=None, error: str | None=None) -> None`

结束某次运行：写入 status/finished_at/output_path（可选 error）。

status 取 success/failed/cancelled 等；output_path 为该次执行的
主产物路径（如 print.pdf、rembg 输出目录），供历史面板回链。
任务目录已删除时静默跳过。

progress 为 (done, total)，用于补齐最终计数。worker 的 finished 事件
不再携带 done/total（进度由结构化 progress 事件实时汇报），因此调用方
传入「最近一次进度」即可让历史记录落到真实完成数，而不是停在中间值。

error 为失败原因（退出码 / worker 的最后一行错误 / "子进程启动失败"）。
⚠️ 必须落盘：worker 起不来的那类失败**没有任何输出**，界面上只有一条
转瞬即逝的 toast，记录里若也只有 ``done=0 total=0``，事后就彻底查不出
原因（用户报「提交失败但没说为什么」，只能靠猜）。

##### `list_node_runs(task_id: str, node_id: str, stage: str | None=None) -> list[dict]`

某**节点实例**的历史执行记录（最新在前）。

B 方案（2026-10-17）：同一步骤的多个节点各跑各的，历史下拉框只该列
本节点跑过的次数。老记录没有 ``node`` 字段 ⇒ 归它的**主节点**
（:meth:`_node_primary`），这样改造前的历史仍能在第一个节点上看到。

##### `node_states(task_id: str) -> dict[str, dict]`

每个**节点实例**最近一次运行的状态与进度（B 方案，步骤条渲染用）。

键是节点 id（``Node_7`` 这种）。语义与 :meth:`stage_states` 逐条对齐：

- ``status/done/total`` 取自**该节点**最近一次运行；
- ``completed`` = 该节点历史上**成功过**（重试失败不该让已出结果的
  节点退回未完成）；
- 额外给 ``stage``，调用方不必再查图。

⚠️ 记录里没有 ``node`` 的（改造前的老记录、以及非节点调用方写进去的）
归属该阶段的**主节点**——所以同阶段只有一个节点的任务里，
``node_states()[主节点]`` 与 ``stage_states()[阶段]`` 逐值相等。

##### `all_stage_runs(task_id: str) -> dict[str, list[dict]]`

整份运行历史（**一次读盘**），键为阶段名、值为最新在前的记录列表。

给"跨阶段比对时间戳"这类一次要看全的场景用：逐个 ``list_stage_runs()``
会把整份 runs.json 读 N 遍（任务多跑过几次就有几十上百 KB）。

##### `clear_synthetic_aggregate_runs(task_id: str) -> list[str]`

删掉本任务**所有**「聚合汇集」合成的 runs 记录，返回被清的
``<阶段>:<run_id>`` 清单。

汇集器写的合成记录都带 ``parameters.aggregate == True``（普通执行没有
这个标记，不受影响）。**重新汇集/改起点时必须先清**：旧起点（或旧
口径）的合成记录描述的是另一份数据——留着它，下游的"这一步完成了吗"
就拿旧记录当真（用户 2026-11-18 任务 0026：起点从去底色改成检测后，
旧 rembg 合成记录让「图片去底色」假显示已完成，而它其实是要重跑的
下游）。清完由 :func:`desktop.services.aggregate_ingest.run_ingest`
按新起点重写该写的那几条。

##### `flow_stages(task_id: str) -> set[str]`

本任务流程里**真实存在**的运行阶段集合（按界面格摊开）。

⚠️ **按"界面格"判定，不按节点**：``detect``（检测版框）与
``detect_submit``（提交检测结果）在界面上折成**同一格**，用户画流程图
时通常只画一个「检测版框」节点。若按"图里有没有这个节点"判，会把
提交那一动作判成"不在流程里"⇒ 进度条上"已提交"的绿点不亮。

读盘失败（文件坏/无任务）一律**当作"一个阶段也不在流程里"**（空集）：
调用方（列表胶囊、``stage_states`` 的 ``in_flow`` 标记）据此不显示、
不断言，**而不是**伪造四个默认阶段——以前这里回 ``set(STAGES)``，
读不到流程的任务在列表里会冒出四个默认胶囊，用户还以为"默认流程
又出现了"（而 ``task_slots`` 读不到时列表 worker 那边是另一套伪造，
两边伪造的还可能对不上）。

⚠️ 键集合不受影响：:meth:`stage_states` 照旧建四个静态键（调用方硬
索引），只是 ``in_flow`` 全是 False。

##### `stage_states(task_id: str) -> dict[str, dict]`

每个阶段最近一次运行的状态与进度（页面步骤条渲染用）。

``status/done/total`` 取自最近一次运行；``completed`` 表示该阶段历史上
是否成功执行过——重试失败不应把已经产出结果的步骤变回未完成。

⚠️ **键集合仍是静态的四个阶段**（调用方大量硬索引，例如
``stage_states(tid)["rembg"]["status"]``），另外给每个键加一个
``in_flow`` 标记表示"这一阶段在本任务的流程图里"。**别把不在流程里
的阶段直接删掉**——那些硬索引会 KeyError，症状是"点了没反应"的崩溃
而不是干净降级。要"只列流程里的阶段"请走 :meth:`flow_stages` 或
``task_slots``。

##### `completed_aggregate_stages(task_id: str) -> list[str]`

这个任务**已经完成**、可作聚合成员节点的阶段清单（按拓扑序）。

口径（用户 2026-11-17 晚 → 2026-11-18 修订）：只列**已经完成**的
节点，**含「提取图片」**——2026-11-18 起「提取」也可以是聚合的起始
节点（"提取只能使用其产生的结果，没有输入源"，汇集器对 extract 只
搬产出），它完成后同样能交得出产物，界面候选（并集）要看得见它。

- extract/detect/rembg/print：``stage_states`` 里 ``completed``（历史
  上成功过，重试失败不算翻案）且 ``in_flow`` 的；
- imposition：没有 runs 记录（纯合成、不走 worker），与列表胶囊同
  一口径——已启用**且**已经有拼版页才算完成；
- 与 ``AGGREGATE_START_STAGES`` 求交后按其顺序返回（= 默认流程拓扑序，
  下拉框选项顺序与流程方向一致）。

---

## `desktop.store.store`

源码：[`desktop/store/store.py`](../../desktop/store/store.py)

TaskStore：任务、阶段、页面标注的统一文件存储入口。

### `class TaskStore(TaskMixin, RunMixin, PageManifestMixin, AnnotationMixin, DraftMixin, ImpositionMixin, UIStateMixin)`

唯一数据入口：组合任务/运行/页面/标注/暂存/拼版/界面状态七个 Mixin，
统一读写文件存储。

数据根目录下含 tasks/（每任务一子目录）及各 JSON 清单
（tasks.json 等）。每个任务目录下：``flow.bpmn``、源文件副本、``state/``
（全部状态侧车 JSON：boxes/pages/print/sizes/runs/ui/rembg_*，按节点副本
带 ``~<节点>``，旁边是同名 ``.owner`` 标记）、``stages/``（产物）、
``drafts/``（用户改过但未执行的参数暂存 + ``drafts/imposition.json``）、
``preview/``（实时预览草稿）与 ``thumbnails/``（全部缩略图缓存）。

⚠️ **任务根不放内部 JSON**（用户 2026-12-20：「希望程序任务目录整洁，
文件和目录都整洁」）。老任务在 :meth:`~TaskMixin.migrate_state_layout`
里一次性搬进 ``state/``。

⚠️ 索引里 ``source_path`` **可以是空串**（创建任务时 PDF 非必需，
用户 2026-10-06）——那种任务叫「空壳任务」，之后用
:meth:`TaskMixin.set_task_source` 补选。取路径的代码**不能**只判
``exists()``：``Path("")`` 是 ``"."``（当前目录），恒"存在"。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(root: Path \| None=None)` | 初始化数据根。 |

##### `__init__(root: Path | None=None)`

初始化数据根。

root 省略时默认用 guji_data_dir()（默认 ~/Documents/gujitools，可在设置页
改）；传入自定义 root 主要用于测试隔离。构造时确保 tasks/ 存在，并把
老任务散在根上的状态侧车搬进 ``state/``（幂等、失败只跳过）。

---

## `desktop.store.tasks`

源码：[`desktop/store/tasks/__init__.py`](../../desktop/store/tasks/__init__.py)

任务索引（tasks.json）与任务目录布局。

2026-11-22 起按职责拆成子包（与本仓 ``utils/pdf_extract/`` 同一模式）：

1. ``constants``：运行阶段清单与界面文案（``STAGES`` / ``STAGE_LABELS`` …）；
2. ``base``     ：共享状态与流程图/开关读盘缓存；
3. ``records``  ：任务索引、任务号水位、任务 CRUD 与聚合任务；
4. ``paths``    ：任务目录布局、产物落点、缩略图缓存、源文件副本；
5. ``diagram``  ：``flow.bpmn`` 解析、槽位投影与降级提示；
6. ``inputs``   ：按图解析阶段/节点的输入供给方与落点；
7. ``readiness``：输入/产物是否已就绪；
8. ``scheduling``：可选步骤开关与状态机装配。

⚠️ 本 ``__init__`` 只做重导出：既有 ``from desktop.store.tasks import X``
全部不变，子模块之间不要反过来导入本包（会形成循环）。

### `class TaskMixin(TaskRecordMixin, TaskLayoutMixin, TaskDiagramMixin, TaskInputMixin, TaskReadinessMixin, TaskSchedulerMixin)`

任务索引读写与任务目录/阶段输出目录的路径推导。

---

## `desktop.store.tasks.base`

源码：[`desktop/store/tasks/base.py`](../../desktop/store/tasks/base.py)

TaskMixin 的共享状态：数据根、流程图/开关读盘缓存与跨 Mixin 声明。

从 ``desktop/store/tasks.py`` 拆出（2026-11-22）：这些缓存与方法原先挂在
唯一的 ``TaskMixin`` 上，供「流程图解析」与「可选步骤开关」两处共用。
各职责 Mixin 都继承本类，组合后的 ``TaskMixin`` 行为不变。

⚠️ 缓存字典**必须是每实例一份**（见各自的注释），所以只声明默认值、
惰性建在实例上。

### `class TaskMixinBase`

共享状态与读盘缓存的宿主（不直接实例化）。

---

## `desktop.store.tasks.diagram`

源码：[`desktop/store/tasks/diagram.py`](../../desktop/store/tasks/diagram.py)

任务流程图（flow.bpmn）的解析、缓存与界面槽位投影。

从 ``desktop/store/tasks.py`` 拆出（2026-11-22）。文件是唯一真源，解析失败
回落默认模板并留下降级原因（见 ``flow_degraded_reason``）。

### `class TaskDiagramMixin(TaskMixinBase)`

流程图的读取/保存、槽位投影与降级提示。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `task_diagram(task_id: str)` | 本任务的**流程图**（``FlowDiagram``：节点类型 + 坐标 + 折点）。 |
| `flow_degraded_reason(task_id: str) -> str` | 本任务的流程图是不是**降级**了（读的是默认模板而非自己的图）。 |
| `save_task_diagram(task_id: str, diagram) -> None` | 把流程图写回 ``tasks/<任务号>/flow.bpmn``（原子写）。 |
| `task_slots(task_id: str) -> tuple[StageSlot, ...]` | 本任务流程投影出的**界面槽位**（步骤条格子 + 两个栈的页号）。 |
| `task_stage_of(task_id: str, bar_index: int) -> str \| None` | 步骤条格序 → **运行阶段**（点节点后反查该跑/该显示什么）。 |

##### `task_diagram(task_id: str)`

本任务的**流程图**（``FlowDiagram``：节点类型 + 坐标 + 折点）。

⚠️ 与 :mod:`desktop.steps.flow`（``FlowDefinition``）的区别：那个是**旧模型**
（阶段序列 + 端口边表），已不再被 store 暴露给界面——页面渲染、运行
顺序、供给方、就绪判据全部走这张图。两者读的
是同一个 ``flow.bpmn``——文件是唯一真源。

读不到 / 文件坏一律**回落默认模板**：界面宁可显示默认流程，也不能
整个详情页打不开。⚠️ 但**回落必须是可见的**——见
:meth:`flow_degraded_reason`。

⚠️ **"解析得动但一个可执行步骤都认不出"也算坏**：那种图会让
:meth:`stage_supplier` 的"在流程里"集合变成空集，于是**每个端口都
解析成 None**（现象是"每一步都说找不到输入"，而流程看起来是有节点的，
极难查）。所以这里判的是"有没有能跑的步骤"，不是"有没有节点"。

⚠️ 第三条最隐蔽：用户在 bpmn.io 里把「图片去底色」改名成「AI 抠图」
——一次完全合法的编辑——所有 ``task`` 节点的名字都认不出来，
``stage_order()`` 就是空，整张自定义图被**静默**判成"坏"并换回默认
流程。所以回落一定要配一条提示，见 ``flow_degraded_reason``。

##### `flow_degraded_reason(task_id: str) -> str`

本任务的流程图是不是**降级**了（读的是默认模板而非自己的图）。

空串 = 正常。⚠️ 这是"自定义流程莫名其妙变回默认"这类报障**唯一**的
线索来源：``task_diagram`` 的回落必须配一条提示，否则用户看到的现象
与"我没改过它"完全一样（用户 2026-10-06）。

##### `save_task_diagram(task_id: str, diagram) -> None`

把流程图写回 ``tasks/<任务号>/flow.bpmn``（原子写）。

⚠️ 只改**流程定义**，不碰任何产物。改完流程后已有产物是否还有效，是
**界面该提示的事**，由调用方判断——store 只管存。

⚠️ 落盘后**只作废**解析缓存，不能拿传进来的这张图回填：调用方给的往往是
编辑器手里的**在制品**（节点 ``stage`` 等派生字段可能是 None），而
``FlowDiagram.load`` 会按节点名把 ``stage`` 补出来——``stage_slots()``
正是吃这个字段。回填未归一化的对象会让步骤条退化成"每格都是空步骤"
（自测 last_stage 6b 当场红）。代价只是保存后多解析一次文件，保存本来
就是低频操作。

##### `task_slots(task_id: str) -> tuple[StageSlot, ...]`

本任务流程投影出的**界面槽位**（步骤条格子 + 两个栈的页号）。

界面的步骤条与阶段寻址都走这里（``docs/tasks/bpm.md`` 的 M2），
不再按``STAGES`` 四步硬索引——自定义流程换了顺序/增删了节点，
步骤条与寻址一起跟着变。折叠规则见
:meth:`desktop.steps.flow.FlowDefinition.stage_slots`。

##### `task_stage_of(task_id: str, bar_index: int) -> str | None`

步骤条格序 → **运行阶段**（点节点后反查该跑/该显示什么）。

返回 ``None`` 说明这一格在本流程里不存在（自定义流程删掉了它），
调用方必须挡住而不是当成第一步。

---

## `desktop.store.tasks.inputs`

源码：[`desktop/store/tasks/inputs.py`](../../desktop/store/tasks/inputs.py)

按流程图解析某阶段/某节点的输入供给方与产物落点。

从 ``desktop/store/tasks.py`` 拆出（2026-11-22）。规则（图优先、静态兜底）
只在这里一份；"输入是否真的就绪"见 ``readiness.py``。

### `class TaskInputMixin(TaskMixinBase)`

阶段/节点粒度的输入解析与落点。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `stage_input(task_id: str, stage: str, port: str='pages', imposition_active: bool=False) -> Path \| None` | 按**本任务的流程定义**解析某阶段某端口的输入绝对路径。 |
| `task_input_dir(task_id: str) -> Path` | **流程入口图片**目录（``stages/input/``）。 |
| `required_stage_inputs(task_id: str, stage: str, imposition_active: bool=False) -> tuple[str, ...]` | 本流程里这一步**真正要等就位**的输入端口。 |
| `stage_supplier(task_id: str, stage: str, port: str, imposition_active: bool=False) -> str \| None` | 本任务里 ``(stage, port)`` 的**实际供给方**（运行时按图求解）。 |
| `node_supplier(task_id: str, node_id: str, port: str, imposition_active: bool=False) -> str \| None` | 本任务里某**节点实例**某端口的实际供给方（返回**节点 id** 或哨兵）。 |
| `node_supplier_stage(task_id: str, node_id: str, port: str, imposition_active: bool=False) -> str \| None` | 节点粒度的供给方，但结果折成**阶段 key**（不是节点 id）。 |
| `node_input(task_id: str, node_id: str, port: str='pages', imposition_active: bool=False) -> Path \| None` | 某**节点实例**某端口输入的绝对路径（带**入口回落**）。 |
| `node_output(task_id: str, node_id: str, port: str='pages', stage: str \| None=None) -> Path` | 某**节点实例**某端口产物的绝对路径（**落点的唯一入口**）。 |
| `required_node_inputs(task_id: str, node_id: str, imposition_active: bool=False) -> tuple[str, ...]` | 某**节点实例**真正要等就位的输入端口（节点粒度的就绪判据）。 |
| `node_ids(task_id: str) -> tuple[str, ...]` | 本任务流程图里**全部可运行节点**的 id（拓扑序）——界面按它建页。 |
| `node_or_stage_output(task_id: str, node_id: str \| None, stage: str, port: str='pages') -> Path` | **落点的统一入口**：有节点按节点取，没节点/没登记回落该阶段的旧落点。 |
| `scoped_stage_dir(task_id: str, node_id: str \| None, name: str) -> Path` | ``stages/<name>`` 的**节点作用域**版本。 |
| `node_stage_of(task_id: str, node_id: str) -> str \| None` | 节点实例 → 它的**运行阶段**（不是界面步骤 key）；认不出返回 ``None``。 |
| `node_primary_of(task_id: str, node_id: str) -> str \| None` | 节点实例 → 它所属阶段的**主节点** id（"沿用旧路径"的那一个）。 |
| `scoped_file_scope(task_id: str, node_id: str \| None) -> dict[str, str \| None]` | 给 ``load_pages``/``save_draft``/``boxes_path`` 这类按节点隔离的读写 |

##### `stage_input(task_id: str, stage: str, port: str='pages', imposition_active: bool=False) -> Path | None`

按**本任务的流程定义**解析某阶段某端口的输入绝对路径。

⚠️ 这是 BPM 化的关键入口：调用方不再问"第三步的图片在哪"，而是问
"这一步的 ``pages`` 输入在哪"——连线由任务的 ``flow.bpmn`` 决定
（没有就用默认流程，与 :data:`desktop.steps.ports.SUPPLIERS` 逐边
相等）。``imposition_active`` 对应那条唯一的**条件连线**（拼版生效
时换上游），以条件名 ``"imposition"`` 传入解析上下文。

⚠️ **沿图回溯不出上游时回落到入口图片目录**（用户 2026-10-06：
「如果某个节点作为第一个节点，一定要可以有输入可用」）。落点是
:func:`desktop.steps.ports.task_input_dir`（``stages/input/``），
界面的「插入图片」也写进那里（见 ``manifest.insert_pages``）。
回落由 :func:`~desktop.steps.ports.resolve_input_with_entry` 统一做，
**只对 ``pages`` 生效**——``boxes``/``pdf`` 没得回落。

##### `task_input_dir(task_id: str) -> Path`

**流程入口图片**目录（``stages/input/``）。

供"没有上游的步骤"当输入：用户往这里放图/从界面插图，第一个节点
（例如自定义流程里的「检测版框」）就拿它当pages 输入。落点由
:data:`desktop.steps.ports.TASK_INPUT_LOCATION` 唯一声明。

##### `required_stage_inputs(task_id: str, stage: str, imposition_active: bool=False) -> tuple[str, ...]`

本流程里这一步**真正要等就位**的输入端口。

规则只在 :func:`desktop.steps.ports.stage_blocking_inputs` 一份（那里
解释了为什么"声明的端口"不能直接当就绪判据：``pdf`` 由任务供给、
``boxes`` 在没有「检测版框」的流程里压根没人产出）。

:param imposition_active: 拼版开关的运行态（调用方传 effective）。

##### `stage_supplier(task_id: str, stage: str, port: str, imposition_active: bool=False) -> str | None`

本任务里 ``(stage, port)`` 的**实际供给方**（运行时按图求解）。

⚠️ **这一步是"运行时跟着图走"的关键**：以前直接查代码里的端口级边表
（``ports.SUPPLIERS``），一旦用户把流程改成不含某一步（例如去掉
「图片去底色」），边表给的供给方就不在流程里了——按它取路径会指向
**永远不会产生的文件**（现象是"PDF排版找不到输入"，而不是流程报错，
极难查）。

规则（先声明、后回退）：
1. 取 ``ports`` 声明的供给方（``print/pages`` 走拼版开关那条特例）；
2. 它**在本流程里**⇒ 就用它；
3. 不在 ⇒ 沿图往前找**最近的、产出该端口的在流程阶段**
   （:meth:`FlowDiagram.nearest_producer`）。

⚠️ **"在流程里"要按"界面格子"判，不能按节点判**：
``detect_submit``（提交检测结果）是第二步内的**第二个动作**，用户画图
时通常不会给它单独开一个节点（界面槽位也把它折回「检测版框」那一格）。
若按"图里有没有这个节点"判，就会认为它不在流程里，于是 ``rembg.pages``
回退到 ``detect`` ——而 ``detect`` 只出坐标、没有裁好的图。
所以判据是"它所属的**界面格**在不在流程里"（:data:`ports.STAGE_STEPS`
给出 stage→step 的折叠关系）。
⚠️⚠️ **图优先，静态表兜底**（2026-10-06 掉头）。原先的规则是**反的**
（"先静态声明、后沿图回退"），后果是 ``ports.SUPPLIERS``——一份**写死在
代码里的默认流程连线**——在它给的供给方还留在流程里时**压过用户画的
连线**。实测两条节点集合相同、连线不同的流程（默认的
``extract→detect→rembg→print`` 与用户自己连的 ``extract→print``），
``print`` 的取图目录**完全一样**——用户明确要求的连线被静默丢弃。
这就是"自定义流程里总是冒出默认流程逻辑"的**病根**：BPM 化只覆盖了
**顺序**，没覆盖**语义**。

现在的规则：

1. **图能给出唯一答案**（沿图可达的产出方恰好一个）⇒ **图说了算**；
2. 图给不出、或给出**多个**（默认流程的「是否拼版」网关就是这种：沿图
   回溯 ``print`` 会同时看到「图片拼版」与「图片去底色」）⇒ 退回静态
   声明 + 条件开关（``ports.print_pages_supplier`` 建模的那一条）；
3. 静态声明是**任务源**哨兵（``extract`` 的 ``pdf``）⇒ 直接返回，它
   本来就没有上游。

⚠️ 第2 条是**确定性**的要求，不是将就：网关分支要用"拼版开关"这个
运行态来选，两条边在图上都是实线，靠遍历顺序选是随机的。

##### `node_supplier(task_id: str, node_id: str, port: str, imposition_active: bool=False) -> str | None`

本任务里某**节点实例**某端口的实际供给方（返回**节点 id** 或哨兵）。

与 :meth:`stage_supplier` 同一套规则（图优先、静态兜底），区别是把
"图说的产出方"落到**节点粒度**：同阶段有多个节点时，喂给 ``node_id``
的是图上那个**具体节点**，而不是"整阶段的主节点"。

##### `node_supplier_stage(task_id: str, node_id: str, port: str, imposition_active: bool=False) -> str | None`

节点粒度的供给方，但结果折成**阶段 key**（不是节点 id）。

:meth:`node_supplier` 回答的是"喂你的是哪个**节点**"（B 方案寻址要用
节点 id）；而"记进 runs 历史、供旧数据判定比对"的那个字段
（``args["source_stage"]`` ← :func:`desktop.services.stale_chain.print_source_switched`）
历来是**阶段 key**（``detect_submit`` / ``imposition``）。两者不是一回事，
所以这里折一道：节点 → 它的运行阶段 →（同格多动作再折）该端口成品的
产出阶段。哨兵值原样透传。

##### `node_input(task_id: str, node_id: str, port: str='pages', imposition_active: bool=False) -> Path | None`

某**节点实例**某端口输入的绝对路径（带**入口回落**）。

与 :meth:`stage_input` 同构，只是把消费方定位到**节点**：没有上游而该
节点确实吃 ``pages`` 时，回落到入口图片目录（``stages/input/``）。

##### `node_output(task_id: str, node_id: str, port: str='pages', stage: str | None=None) -> Path`

某**节点实例**某端口产物的绝对路径（**落点的唯一入口**）。

``stage`` 缺省取节点自身的阶段；显式给时表示"同一步骤的第二个动作"
（如 ``detect`` 节点的 ``detect_submit`` 裁图落点）。主节点沿用旧落点，
副本落到 ``~<node_id>`` 后缀的副本落点。

##### `node_or_stage_output(task_id: str, node_id: str | None, stage: str, port: str='pages') -> Path`

**落点的统一入口**：有节点按节点取，没节点/没登记回落该阶段的旧落点。

主节点与"没有节点信息"（程序化调用、旧测试探针）都拿到 ``stages/<阶段>``
——与改造前逐字节相同。副本节点拿到 ``stages/<阶段>~<节点>``。

调用方（执行端、取图、缩略图）一律走它，别自己 ``if node:`` 分叉：
分叉处漏一处，就是"副本节点跑完产物写到主节点去了"。

##### `scoped_stage_dir(task_id: str, node_id: str | None, name: str) -> Path`

``stages/<name>`` 的**节点作用域**版本。

主节点/无节点 ⇒ ``stages/<name>``（零迁移）；副本 ⇒
``stages/<name>~<节点>``。用于**没有登记在 STAGE_LOCATIONS 里**的
辅助目录（如 detect 的标注图目录）。

##### `scoped_file_scope(task_id: str, node_id: str | None) -> dict[str, str | None]`

给 ``load_pages``/``save_draft``/``boxes_path`` 这类按节点隔离的读写
用的**作用域参数**：``{"node_id": …, "primary_id": …}``。

统一在这里算，调用方不必各自去查"谁是主节点"——那是**只有图知道**的
事实（见 :meth:`~desktop.steps.bpmn_diagram.FlowDiagram.primary_of`），
散在各处迟早漂移。``node_id`` 为空时给 ``{"node_id": None,
"primary_id": None}``，所有读写都落回**旧路径**（零迁移）。

---

## `desktop.store.tasks.paths`

源码：[`desktop/store/tasks/paths.py`](../../desktop/store/tasks/paths.py)

任务目录布局与各类落点：产物目录、预览草稿、缩略图缓存、源文件副本。

从 ``desktop/store/tasks.py`` 拆出（2026-11-22）。落点的唯一事实来源仍是
``desktop.steps.ports``——这里只做路径推导，不读写业务数据。

### `class TaskLayoutMixin(TaskMixinBase)`

任务目录布局、产物落点与缓存目录（路径推导）。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `state_dir(task_id: str) -> Path` | 任务**状态侧车**目录：``tasks/<任务号>/state/``。 |
| `state_path(task_id: str, name: str) -> Path` | 某个状态侧车文件的路径：``tasks/<任务号>/state/<name>``。 |
| `migrate_state_layout() -> list[str]` | 把散在任务根的旧侧车 JSON 搬进 ``state/``（**幂等**、只搬不删）。 |
| `task_dir(task_id: str) -> Path` | 任务根目录：tasks/<任务号>。 |
| `stage_dir(task_id: str, stage: str) -> Path` | 某阶段的输出目录：tasks/<任务号>/stages/<阶段>。 |
| `artifact(task_id: str, stage: str, port: str='pages') -> Path` | 某阶段某端口的产物绝对路径（**落点的唯一入口**）。 |
| `extract_output_dir(task_id: str) -> Path` | 提取图片直接位于 stages/extract（无 PDF 名/嵌套子目录）。 |
| `rembg_output_dir(task_id: str) -> Path` | 步骤三成品图片目录（「执行去底色」产出，print 阶段从此取图）。 |
| `rembg_preview_dir(task_id: str, node_id: str \| None=None, primary_id: str \| None=None) -> Path` | 去底色「实时调整」的**草稿目录**（``tasks/<任务号>/preview/rembg[~节点]``）。 |
| `clear_rembg_preview(task_id: str, node_id: str \| None=None) -> None` | 清空去底色的实时预览草稿（正式执行开始前调用；失败不抛）。 |
| `rembg_offsets_path(task_id: str, node_id: str \| None=None, primary_id: str \| None=None) -> Path` | **逐张图片**阈值偏移的存储文件（黑名单法，只记非 0 的图片）。 |
| `load_rembg_offsets(task_id: str, node_id: str \| None=None, primary_id: str \| None=None) -> dict[str, int]` | 读逐张偏移表 ``{页名: offset}``（只含非 0 项；坏文件当空表）。 |
| `rembg_offset(task_id: str, image_key: str, node_id: str \| None=None, primary_id: str \| None=None) -> int` | 某张图片的阈值偏移（没记录过 = 0）。 |
| `save_rembg_offset(task_id: str, image_key: str, offset: int, node_id: str \| None=None, primary_id: str \| None=None) -> None` | 记录某张图片的阈值偏移；**offset=0 就删掉这一项**（黑名单法）。 |
| `rembg_algorithms_path(task_id: str, node_id: str \| None=None, primary_id: str \| None=None) -> Path` | **逐张图片**去底色算法的存储文件（只记用户单独改过的图片）。 |
| `load_rembg_algorithms(task_id: str, node_id: str \| None=None, primary_id: str \| None=None) -> dict[str, str]` | 读逐张算法表 ``{页名: 算法 key}``；坏文件/未知算法当没记录。 |
| `rembg_algorithm(task_id: str, image_key: str, node_id: str \| None=None, primary_id: str \| None=None) -> str` | 某张图片单独指定的算法；没记录过 = 默认 Otsu。 |
| `save_rembg_algorithm(task_id: str, image_key: str, algorithm: str, node_id: str \| None=None, primary_id: str \| None=None) -> None` | 记录某张图片的算法（用户确实在这张图上改过时才调用）。 |
| `clear_rembg_page_params(task_id: str, node_id: str \| None=None, primary_id: str \| None=None) -> None` | 清空**逐张**去底色参数（阈值偏移表 + 逐张算法表 + 单页参数台账）。 |
| `rembg_live_params_path(task_id: str, node_id: str \| None=None, primary_id: str \| None=None) -> Path` | **单页实时调整的参数台账**：``{页名: 该页成品是按哪份参数算的}``。 |
| `load_rembg_live_params(task_id: str, node_id: str \| None=None, primary_id: str \| None=None) -> dict[str, dict]` | 读单页参数台账 ``{页名: {参数键: 值}}``；坏文件/坏条目当没有。 |
| `save_rembg_live_param(task_id: str, image_key: str, snapshot: dict, node_id: str \| None=None, primary_id: str \| None=None) -> None` | 记下"这一页的成品是按 ``snapshot`` 这份参数算出来的"（失败静默）。 |
| `clear_rembg_live_params(task_id: str, node_id: str \| None=None, primary_id: str \| None=None) -> None` | 清空单页参数台账（整批执行开始前调用；失败静默）。 |
| `drop_rembg_live_param(task_id: str, image_key: str, node_id: str \| None=None, primary_id: str \| None=None) -> None` | 删掉某一页的台账条目（那条记录不再可信时调用；空表删文件）。 |
| `imposition_output_dir(task_id: str) -> Path` | 「图片拼版」产出的成品拼版页图目录（列表顺序即页序）。 |
| `print_output_pdf(task_id: str) -> Path` | print 阶段产物 print.pdf 的完整路径。 |
| `stage_output_dir(task_id: str, stage: str, node_id: str \| None=None) -> Path` | 返回某阶段（GUI）应写入的输出目录。 |
| `workset_dir(task_id: str) -> Path` | 已废弃：检测/去底直接读 extract 输出目录，不再物化输入副本。 |
| `runs_config_dir(task_id: str) -> Path` | 子进程执行配置（run-*.json / detect-config.json）。 |
| `thumbnails_dir(task_id: str, name: str, node_id: str \| None=None) -> Path` | 按**节点作用域**取一个缩略图缓存目录：``thumbnails/<名>[~<节点>]``。 |
| `input_thumbnails_dir(task_id: str) -> Path` | **入口图片**的缩略图缓存：``thumbnails/input/``。 |
| `entry_thumb_path(task_id: str, image: Path \| str) -> Path \| None` | 一张入口图片在 :meth:`input_thumbnails_dir` 里的缓存缩略图路径。 |
| `print_manage_thumbnails_dir(task_id: str) -> Path` | PDF排版「管理图片」弹窗的缩略图缓存：``thumbnails/print_manage/``。 |
| `source_thumbnails_dir(task_id: str) -> Path` | 源 PDF 页缩略图：导入即生成，PDF 预览直接复用，永不清理。 |
| `rembg_thumbnails_dir(task_id: str, node_id: str \| None=None) -> Path` | 第四步缩略图缓存：去底色阶段随成品图一并生成， |
| `imposition_thumbnails_dir(task_id: str, node_id: str \| None=None) -> Path` | 拼版页左列缩略图缓存（每页取第一张源图，``book_key`` 命名）。 |
| `imposition_page_thumbs_dir(task_id: str, node_id: str \| None=None) -> Path` | 拼版**页面效果缩略图实体**目录：``tasks/<id>/thumbnails/imposition_pages/``。 |
| `copy_source_to_task(task_id: str, source_path: Path) -> Path` | 导入时在任务目录下保留一份源文件副本（原子落地）。 |
| `source_copy_path(task_id: str) -> Path \| None` | 任务目录里的 PDF 备份路径；没有备份返回 None。 |
| `ensure_source_copy(task_id: str) -> Path \| None` | 保证任务目录里有 PDF 备份；缺了就按索引里的 source_path 补一份。 |

##### `state_dir(task_id: str) -> Path`

任务**状态侧车**目录：``tasks/<任务号>/state/``。

⚠️ **不自动创建**：任务目录被删掉后仍在跑的子进程回调不该把目录复活
（与 ``write_json`` 的同一条纪律）。建任务 / 迁移时负责创建它。

##### `migrate_state_layout() -> list[str]`

把散在任务根的旧侧车 JSON 搬进 ``state/``（**幂等**、只搬不删）。

老任务（2026-12-20 之前建）的 ``boxes.json`` 等都在任务根。这里逐任务
搬一次，返回搬动清单（给日志/自测用）：

- 目标已存在 ⇒ 跳过（不覆盖；旧文件留在原地，用户确认后自己清）；
- 搬 JSON 的同时把旁边的 ``*.owner`` 标记一起搬（它们是元数据，留下
  会变成根目录下的孤儿文件）；
- 单个文件搬不动（占用/权限）⇒ 跳过，下次启动再试，绝不半途删。

##### `task_dir(task_id: str) -> Path`

任务根目录：tasks/<任务号>。

⚠️ **必须校验形状**（2026-09-26 审计）：`task_id` 会被直接拼进路径，而
`delete_task` 对它做 `rmtree`。`tasks.json` 就在用户的文档目录下、可被
外部编辑或别的工具写坏，一旦出现 `"id": "..\..\somewhere"` 就会
**越界删除任务目录之外的东西**。这里只认 `create_task` 生成的形状。

##### `artifact(task_id: str, stage: str, port: str='pages') -> Path`

某阶段某端口的产物绝对路径（**落点的唯一入口**）。

⚠️ 这四个 ``*_output_dir`` 方法以前各自写死了路径，是"加一步要改四处"
的根源；现在它们都转调到这里，而落点表
（:data:`desktop.steps.ports.STAGE_LOCATIONS`）是唯一事实来源。
加一步 = 加一行表，不用动 store。

##### `rembg_preview_dir(task_id: str, node_id: str | None=None, primary_id: str | None=None) -> Path`

去底色「实时调整」的**草稿目录**（``tasks/<任务号>/preview/rembg[~节点]``）。

⚠️ 只在**本步还没成功执行过**时用（用户 2026-12-12 口径）：
- 那时下游本来就没有输入，改参数算出的图只该在本步看，不能落进
  ``stages/rembg``（否则拼版 / 第四步会把它当正式产物）；
- 也顺手不写 ``rembg_methods`` 侧车（``ports.rembg_methods_path`` 只认
  ``stages/`` 下的目录，草稿目录天然不命中，正好）。

本步跑成功过之后，单张调整**直接覆盖正式成品**，本目录退休（查看器也
不再传它，见 ``page_preview``）；全量执行开始时整体清空
（见 ``RembgLiveMixin._drop_live_results``）。

##### `rembg_offsets_path(task_id: str, node_id: str | None=None, primary_id: str | None=None) -> Path`

**逐张图片**阈值偏移的存储文件（黑名单法，只记非 0 的图片）。

主节点沿用 ``rembg_offsets.json``；同一步骤的副本节点落
``rembg_offsets~<节点>.json``（与 ``boxes`` / ``pages`` 同一套命名）。

##### `save_rembg_offset(task_id: str, image_key: str, offset: int, node_id: str | None=None, primary_id: str | None=None) -> None`

记录某张图片的阈值偏移；**offset=0 就删掉这一项**（黑名单法）。

⚠️ 只在用户**确实改过**这张图时调用；整表很小，读改写即可，不要为它
再造缓存。

##### `rembg_algorithms_path(task_id: str, node_id: str | None=None, primary_id: str | None=None) -> Path`

**逐张图片**去底色算法的存储文件（只记用户单独改过的图片）。

主节点沿用 ``rembg_algorithms.json``；同一步骤的副本节点落
``rembg_algorithms~<节点>.json``（与 ``rembg_offsets`` 同一套命名）。

##### `save_rembg_algorithm(task_id: str, image_key: str, algorithm: str, node_id: str | None=None, primary_id: str | None=None) -> None`

记录某张图片的算法（用户确实在这张图上改过时才调用）。

⚠️ 与 offset 的「黑名单法」不同：这里**连默认值 otsu 也照存**。
原因是算法没有"0 等价未设置"的哨兵——用户明确把某页设回 otsu 时，
它必须继续留在表里，不能被后续的全局值覆盖。

##### `clear_rembg_page_params(task_id: str, node_id: str | None=None, primary_id: str | None=None) -> None`

清空**逐张**去底色参数（阈值偏移表 + 逐张算法表 + 单页参数台账）。

「更新图片去底色」开跑前调用（用户 2026-12-12：更新 = 按当前面板的算法
覆盖整批，手动调过的逐张参数一并作废）。两张表都是"只有用户改过才有
条目"的稀疏表，整表删掉即回到全 0 / 面板默认算法；删完不留空文件
（与 ``save_rembg_offset`` 的"空表删文件"同一口径，别留一堆 `{}`）。
失败静默：参数清不掉不该挡住整批执行（最坏结果只是这一轮沿用旧覆盖）。

``rembg_live_params``（单页实时调整的参数台账）一并清：整批重算会把
每一页都按面板参数重写，台账里"某页是按旧参数算的"随之失效。

##### `rembg_live_params_path(task_id: str, node_id: str | None=None, primary_id: str | None=None) -> Path`

**单页实时调整的参数台账**：``{页名: 该页成品是按哪份参数算的}``。

主节点沿用 ``rembg_live_params.json``；同一步骤的副本节点落
``rembg_live_params~<节点>.json``（与 ``rembg_offsets`` 同一套命名）。

为什么需要它（用户 2026-12-12 追问"切图会不会又去一遍底色"）：内存里
的台账（``RembgLiveMixin._live_done``）一重启就没了，于是"这页是我刚才
单张调出来的、参数没变"这件事只剩**上次全量执行**那份参数可比 —— 两边
对不上就会白算一遍（结果一模一样，用户看到的是白闪 + 白等）。把这份
快照落到任务目录里，切回这张图就能直接显示、不重算。

##### `load_rembg_live_params(task_id: str, node_id: str | None=None, primary_id: str | None=None) -> dict[str, dict]`

读单页参数台账 ``{页名: {参数键: 值}}``；坏文件/坏条目当没有。

⚠️ 这里**不校验具体键**（口径在 ``services.rembg_live`` 的那一份常量，
store 不该复制一遍）：比对时宿主只取 ``PREVIEW_PARAM_KEYS`` 里的键，
缺的键自然不等 ⇒ 最多白算一次、随后被新快照覆盖，不会算出错图。

##### `save_rembg_live_param(task_id: str, image_key: str, snapshot: dict, node_id: str | None=None, primary_id: str | None=None) -> None`

记下"这一页的成品是按 ``snapshot`` 这份参数算出来的"（失败静默）。

与 offset/算法两张表的差别：那两张记的是**用户的选择**，这张记的是
**成品的出处**——所以整批执行前要清、单页算成功才写。

##### `drop_rembg_live_param(task_id: str, image_key: str, node_id: str | None=None, primary_id: str | None=None) -> None`

删掉某一页的台账条目（那条记录不再可信时调用；空表删文件）。

唯一调用方是"结果回来了但上屏/刷新失败"的兜底：此时盘上这条记录已经
在说谎（它说"这页是按这份参数算的"，用户屏幕却不是），必须撤掉才能让
下一次重算；顺手保持与 ``save_rembg_offset`` 一致的"空表不留空文件"。

##### `imposition_output_dir(task_id: str) -> Path`

「图片拼版」产出的成品拼版页图目录（列表顺序即页序）。

拼版节点**生效**时（选择态为真且有拼版页），第四步「PDF排版」与它的
待打印列表一律从这里取图；否则仍从 ``rembg_output_dir`` 取。

##### `stage_output_dir(task_id: str, stage: str, node_id: str | None=None) -> Path`

返回某阶段（GUI）应写入的输出目录。

rembg 返回成品图目录、print 返回 print.pdf 所在目录。

##### `workset_dir(task_id: str) -> Path`

已废弃：检测/去底直接读 extract 输出目录，不再物化输入副本。

仅为清理历史遗留目录保留（老版本任务目录下可能仍有 workset/）。

##### `thumbnails_dir(task_id: str, name: str, node_id: str | None=None) -> Path`

按**节点作用域**取一个缩略图缓存目录：``thumbnails/<名>[~<节点>]``。

主节点/无节点 ⇒ ``thumbnails/<名>``（旧路径，**零迁移**）；副本节点 ⇒
``thumbnails/<名>~<节点>``。规则由 :func:`desktop.steps.ports.scoped_name`
唯一给出，与产物落点（``stages/<阶段>~<节点>``）同一套——同一步骤有多个
节点时各自的缩略图缓存互不覆盖（用户 2026-10-17：「缩略图目录也要
按节点这样处理」）。

##### `input_thumbnails_dir(task_id: str) -> Path`

**入口图片**的缩略图缓存：``thumbnails/input/``。

用户 2026-10-17：流程第一个节点是「检测版框 / 图片去底色 / 图片拼版 /
PDF排版」时，它的输入是用户直接放进 ``stages/input/`` 的那批图——此前
左栏只能现解码原图（几千像素的扫描图）。现在**导入即按图键生成**到这份
缓存里，左栏直接读小图。

⚠️ **不按节点分**：入口图片目录（``stages/input/``）是**整个任务共用**
的（所有无上游的节点都回落到它），所以缓存也与它同作用域（任务级）。

##### `entry_thumb_path(task_id: str, image: Path | str) -> Path | None`

一张入口图片在 :meth:`input_thumbnails_dir` 里的缓存缩略图路径。

没有缓存、或缓存比源图旧/体积像截断，一律返回 ``None``（调用方回落到
真图解码）。按**图键**命名（``book_key``：文件名+大小+路径指纹）——入口
图片名字五花八门，按序号会张冠李戴（与 ``thumb_cache_worker`` 同一规则）。

##### `print_manage_thumbnails_dir(task_id: str) -> Path`

PDF排版「管理图片」弹窗的缩略图缓存：``thumbnails/print_manage/``。

这一份覆盖**待打印条目 + 已删除条目**（拼版成品、手动插入图、入口图、
去底色成品都可能进来），按 ``book_key``（图文件路径指纹）命名。弹窗
打开时只读这些小图，不再同步解码原图（用户 2026-11-02「弹窗打开慢」）。

⚠️ 删除图片的小图**不删**：「插入图片 → 删除恢复」还要显示它；哪些
缩略图"在用"由 ``print.json`` 的 ``pages`` / ``deleted_pages`` 声明
（就是用户说的"用配置文件表示"）。不按节点分：``print.json`` 本身按节点。

##### `source_thumbnails_dir(task_id: str) -> Path`

源 PDF 页缩略图：导入即生成，PDF 预览直接复用，永不清理。

⚠️ **不按节点分**：它来自**源 PDF**（一本书一份），同一步骤的多个提取
节点产出的页图同名同页号，共用这份按页号命名的缓存是正确且省事的。

##### `rembg_thumbnails_dir(task_id: str, node_id: str | None=None) -> Path`

第四步缩略图缓存：去底色阶段随成品图一并生成，
缩略条直接复用，不必每次现解码 6000px 的原图。

⚠️ 按**节点**取（B 方案）：两个「图片去底色」节点各有各的成品产物
（``stages/rembg[~<节点>]``），缩略图缓存也跟着分（裸名 ``print`` /
``print~<节点>``），否则副本节点会命中主节点的缩略图（张冠李戴）。

##### `imposition_thumbnails_dir(task_id: str, node_id: str | None=None) -> Path`

拼版页左列缩略图缓存（每页取第一张源图，``book_key`` 命名）。

⚠️ 与独立拼图页的 ``singletask/imposition/`` **各归各**（用户
2026-10-04 明确「singletask 和 taskdetail 不是一回事」）：任务缓存
随任务目录走，``delete_task`` 整体清理时一并清掉；两边只共用组件与
``ImageThumbCacheWorker``，**不共用缓存根**。

##### `imposition_page_thumbs_dir(task_id: str, node_id: str | None=None) -> Path`

拼版**页面效果缩略图实体**目录：``tasks/<id>/thumbnails/imposition_pages/``。

与 :meth:`imposition_thumbnails_dir`（页内**单张源图**的缩略图）
不是一层：这里放按版面合成的**整页**实体，``page1.jpg`` 从第一页
起数，映射数据（页号 ↔ 文件 ↔ 内容签名）在同目录 ``index.json``
（用户 2026-10-09：「缩略图实体其实没有生成落地……组合成拼版图片
应该另外放在一个目录中，直接按照 page1 page2 命名，注意做好映射
数据」）。随任务目录走，``delete_task`` 一并清掉。

⚠️ 按**节点**取（B 方案）：两个「图片拼版」节点各有各的版面文档与
合成产物，缩略图实体也跟着分（``imposition_pages[~<节点>]``）。

##### `copy_source_to_task(task_id: str, source_path: Path) -> Path`

导入时在任务目录下保留一份源文件副本（原子落地）。

⚠️ 复制本身可能是在**后台线程**里做的（见
``desktop/workers/serial_jobs.py``），而详情页/预览随时会来读这份
副本，所以走 ``copy_file_atomic``：写 ``.part`` 再 ``os.replace``，
别人不会读到半截 PDF。

##### `source_copy_path(task_id: str) -> Path | None`

任务目录里的 PDF 备份路径；没有备份返回 None。

⚠️ 后续所有操作（详情页预览、extract 入参…）**都必须用它**，不能用
``task['source_path']``：源文件在用户磁盘上，会被移动/改名/删除，
一走就「渲染失败」。备份随任务走，任务才是自包含的。

##### `ensure_source_copy(task_id: str) -> Path | None`

保证任务目录里有 PDF 备份；缺了就按索引里的 source_path 补一份。

老任务（导入时复制失败）或备份被误删时靠它自愈；源也一起没了就
返回 None，调用方负责提示。

---

## `desktop.store.tasks.readiness`

源码：[`desktop/store/tasks/readiness.py`](../../desktop/store/tasks/readiness.py)

输入/产物"是否已就绪"的判据（目录有货 + 上游动作真的跑过）。

从 ``desktop/store/tasks.py`` 拆出（2026-11-22）：路径怎么找见 ``inputs.py``，
这里只管"这份输入现在算不算数"。

### `class TaskReadinessMixin(TaskMixinBase)`

就绪判据（阶段粒度与节点粒度）。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `node_action_executed(task_id: str, node_id: str \| None, stage: str) -> bool` | 某**节点实例**的某个动作是否成功执行过。 |
| `detect_submit_fresh(task_id: str, node_id: str \| None=None) -> bool` | 「提交检测结果」的裁图是否对应**最近一次成功的「检测版框」**。 |
| `node_input_effective(task_id: str, node_id: str, port: str='pages', imposition_active: bool=False) -> bool` | 本节点某端口的输入**现在该不该有数据**。 |
| `stage_input_effective(task_id: str, stage: str, port: str='pages', imposition_active: bool=False) -> bool` | :meth:`node_input_effective` 的**阶段粒度**版本（没有节点信息时用）。 |

##### `node_action_executed(task_id: str, node_id: str | None, stage: str) -> bool`

某**节点实例**的某个动作是否成功执行过。

⚠️ ``detect`` 与 ``detect_submit`` 是同一个节点的两个动作，各有各的
执行记录：只跑了检测、还没提交时，``detect_submit`` 必须为 False，
否则「图片去底色」会提前把未裁好的图当成上游产物（用户 2026-11-03）。

##### `detect_submit_fresh(task_id: str, node_id: str | None=None) -> bool`

「提交检测结果」的裁图是否对应**最近一次成功的「检测版框」**。

用户规则（2026-11-03）：检测版框是**两个动作**（检测 + 提交），
两次都执行了下一步才有数据。检测又成功跑过一次而没重新提交时，
``stages/detect``（提交产物）里的裁图还是旧框裁出来的——它是去底色的
**输入**，不该继续生效（否则用户看到"改了框、还没提交，去底色
却已经有图"）。

``_preview_run_id`` 是提交时写进执行记录的检测 run_id（见
``submit.py::_run_detect_submit_unchecked``）。老记录没有该字段时
**不判过期**——宁可少拦一次，也不误伤改造前跑过的任务。

##### `node_input_effective(task_id: str, node_id: str, port: str='pages', imposition_active: bool=False) -> bool`

本节点某端口的输入**现在该不该有数据**。

判据 = **目录里有东西** 且 **上游产出该端口的动作已成功执行**。
⚠️ 只看目录不够：预览落图、历史残留、手工拷图都会让目录"看起来有货"，
但上游若没成功执行过就不能算正式输入；检测与提交是两步，还要对账
（见 :meth:`detect_submit_fresh`）。

---

## `desktop.store.tasks.records`

源码：[`desktop/store/tasks/records.py`](../../desktop/store/tasks/records.py)

任务索引（tasks.json）读写、任务号水位与任务增删改查。

从 ``desktop/store/tasks.py`` 拆出（2026-11-22）：只管**记录**，不推导路径
落点（见 ``paths.py``）也不解析流程图（见 ``diagram.py``）。

### `class TaskRecordMixin(TaskMixinBase)`

任务索引读写与任务 CRUD（含聚合任务）。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `next_task_no() -> str` | 下一个任务号（**预测值**）：当前最大号 + 1，参考索引、磁盘目录与水位。 |
| `default_task_name() -> str` | 默认任务名「任务#XXXX」（XXXX = 预测的下一个任务号）。 |
| `find_tasks(source_hash: str) -> list[dict]` | 按源文件指纹查重，返回全部命中的任务记录（可能多条）。 |
| `list_tasks() -> list[dict]` | 全部任务，按 updated_at 倒序（最近改动的排在前面）。 |
| `get_task(task_id: str) -> dict \| None` | 按任务号取任务记录；不存在返回 None。 |
| `create_task(source_path: Path \| str \| None, source_hash: str, name: str='', duplicate_confirmed: bool=False, flow: FlowDefinition \| None=None, flow_layout: FlowLayout \| None=None, diagram=None, template_flow=None) -> str` | 新建任务并返回任务号（四位零填充）。 |
| `create_aggregate_task(members: list[str], member_stage: str='', name: str='', diagram=None, member_stages: list[str] \| None=None) -> str` | 新建**聚合任务**并返回任务号（四位零填充）。 |
| `set_aggregate_start(task_id: str, stage: str) -> bool` | 改**已建好的**聚合任务的起始节点（用户 2026-11-18）。 |
| `set_task_source(task_id: str, source_path: Path \| str, source_hash: str \| None=None) -> bool` | 给**已建好但还没有 PDF** 的任务补上源文件（用户 2026-10-06）。 |
| `rename_task(task_id: str, name: str) -> bool` | 改任务名称（用户 2026-10-06："任务名非必需，可随时修改"）。 |
| `update_task(task_id: str, status: str) -> None` | 更新任务状态与 updated_at；任务号不存在时静默忽略。 |
| `delete_task(task_id: str) -> bool` | 删除任务及其中间产物，返回是否真的删掉。 |

##### `next_task_no() -> str`

下一个任务号（**预测值**）：当前最大号 + 1，参考索引、磁盘目录与水位。

给界面做**占位提示**用（如创建页的默认任务名「任务#0007」）。

⚠️ 它只是预测：``create_task`` 真正占号是原子的（``mkdir
exist_ok=False``，被抢就顺延），所以并发/历史残留时**实际拿到的号
可能比这里大**。因此：
- 界面拿它显示"将要用的名字"可以（占位文字而已）；
- **落库时不要信它**——默认名一律由 :meth:`create_task` 用**实际
  分配到的** ``task_id`` 现算（见 :meth:`default_task_name`），
  否则名字里的序号会和任务号对不上（用户会以为"任务#0008"就是
  0008 号任务，结果落在 0009 上）。

⚠️ 它**不回收**已删除的号（见 :meth:`_bump_max_allocated`）：删掉 0020
之后这里给的是 0021，不是 0020。

##### `default_task_name() -> str`

默认任务名「任务#XXXX」（XXXX = 预测的下一个任务号）。

只给界面做 **placeholder / 提示**用；真正落库时
:meth:`create_task` 会用实际号重算一遍（见该方法的同名参数说明）。

##### `create_task(source_path: Path | str | None, source_hash: str, name: str='', duplicate_confirmed: bool=False, flow: FlowDefinition | None=None, flow_layout: FlowLayout | None=None, diagram=None, template_flow=None) -> str`

新建任务并返回任务号（四位零填充）。

任务号取当前最大号 +1，同时参考索引与磁盘目录；若两者不一致导致号被
占用则继续顺延。创建时会预建 stages/runs/state/thumbnails/source
子目录，但不复制源文件（由 copy_source_to_task 负责）。

``diagram`` 是**自定义流程图**（创建任务页传进来，见 ``docs/tasks/bpm.md``）：
给了就把本任务自己的 ``flow.bpmn`` 写成这张图（节点类型 + 坐标 + 折点）。
不给就**字节拷贝**默认模板 ``task_default.bpmn``——默认流程的真源是那个
文件，不是代码（见 bpm.md「铁律」）。

⚠️ ``flow`` / ``flow_layout`` 是**旧模型**（``FlowDefinition``）的入口，
只为兼容旧调用方保留；**新的调用方一律走 ``diagram``**。给 ``flow`` 时
会经 ``template_flow`` 落盘（那条路会丢掉 ``guji:port``，别用）。

⚠️ **取号靠"目录创建的原子性"，不靠"先查后建"**（2026-09-26 审计）：
单例守卫是**按构建目录**判定的，开发版与安装版会同时运行、共用同一个
数据目录（`desktop/single_instance.py` 明说了）。两个进程会算出同一个
`_next_task_no()`、同时通过"号没被占用"的检查 → 拿到同一个任务号、
写同一个目录、索引里互相覆盖（一个任务凭空消失）。
`mkdir(exist_ok=False)` 在文件系统层是原子的：抢不到就顺延取号。

**源文件与任务名都可以不给**（用户 2026-10-06：「PDF 输入不是必须的」
＋「任务名称可以有默认的」）：

- ``source_path`` 传 ``None``/空 ⇒ 索引里的 ``source_path`` 存空串。
  详情页据此显示「尚未选择 PDF」并给出补选入口，而不是弹「PDF 缺失」
  的错误框——那是「文件丢了」，与「还没选」完全是两回事。
- ``name`` 传空 ⇒ 用 :meth:`default_task_name` 的格式，序号取**这里
  实际分配到的** ``task_id``（不是 ``next_task_no()`` 的预测值：占号
  可能顺延，用预测值会让「任务#0008」落在 0009 号任务上）。

##### `create_aggregate_task(members: list[str], member_stage: str='', name: str='', diagram=None, member_stages: list[str] | None=None) -> str`

新建**聚合任务**并返回任务号（四位零填充）。

聚合任务（用户 2026-11-17）：选几个**已有任务**在各自节点上的产物
作输入（顺序有意义，决定合并页序）。与 :meth:`create_task` 的差别：

- **不吃源文件**：索引里 ``source_path`` 存空串（详情页按"尚未选择
  PDF"处理）。运行期的输入是成员任务的产物——创建之后由
  :mod:`desktop.services.aggregate_ingest` 在后台按成员顺序汇集进来
  （输入落到入口目录、产出落到同一步骤的产物目录，起点记为已完成）；
- 索引多四个字段：``kind="aggregate"``（列表加标记、弹窗选择器
  排除聚合任务嵌套聚合）、``members``（成员任务号，**按用户排序**）、
  ``member_stages``（与 members 对齐的节点 key 清单；界面 2026-11-17
  本轮改回**全体共用一个起始节点**，所以创建页传来的值都相同，
  字段形状保持不变——老任务里仍可能逐成员不同）、``member_stage``
  （成员节点里**拓扑序最早**的那个——派生流程从它开始，"前面的丢弃，
  后面的接上"）；
- ``flow.bpmn`` **永远不是**默认模板的字节拷贝：给了 ``diagram``
  （用户在创建面板里编辑过的派生图）就落它；没给就落
  :func:`desktop.steps.aggregate.derive_aggregate_diagram` 派生的图
  ——模板里有 extract，对聚合任务语义不对。

``members`` 里出现不存在的任务号时抛 ``ValueError``（聚合任务指向
一个不存在的任务等于埋雷，宁可当场炸在创建时）。``member_stages``
不给（旧口径）⇒ 全体成员都用 ``member_stage``；给了 ⇒ 按清单逐个
校验（长度必须与成员数一致、每个都在允许清单里），``member_stage``
由清单**重新推导**（取最早），传什么都以推导为准。

##### `set_aggregate_start(task_id: str, stage: str) -> bool`

改**已建好的**聚合任务的起始节点（用户 2026-11-18）。

用户原话：「起始节点可以切换变更，如果变更了保存流程的时候，提示起始
节点丢失，聚合任务之前历史处理数据都丢失」。所以这里只管改 record
里的 ``member_stage`` / ``member_stages``（全体成员同一口径，与创建时
一致）；**作废旧数据、按新起点重新汇集**由调用方（流程页 → 详情页
``restart_aggregate_ingest``）负责——store 不碰磁盘产物。

⚠️ ``member_stage`` 是汇集器唯一认的起点（``aggregate_ingest.plan_ingest``
读它），改完必须与**新流程图**对得上：调用方要同时保存按新起点派生的
流程，否则详情页的起点节点找不到。

任务不存在/不是聚合任务/节点不合法 ⇒ 返回 ``False``。

##### `set_task_source(task_id: str, source_path: Path | str, source_hash: str | None=None) -> bool`

给**已建好但还没有 PDF** 的任务补上源文件（用户 2026-10-06）。

创建任务时 PDF 非必需，所以会出现"空壳任务"；补选入口（详情页页头
的 PDF 按钮）走这里：改索引里的 ``source_path``/``source_hash``
并把文件复制进任务目录。**只改索引不复制**不行——详情页与各阶段
一律读任务目录里的副本（见 :meth:`source_copy_path`）。

``source_hash`` 给了才写指纹（调用方在后台算好了；store 不引哈希
实现，详见类文档的分工）。⚠️ **指纹必须写进去**：它是"这个 PDF 是不是
已经导入过"的唯一判据（``find_tasks``），不写的话换过一次源之后
判重立刻失效。

返回是否真的改了（任务不存在/路径没给/文件不在/复制失败返回 ``False``）。

##### `rename_task(task_id: str, name: str) -> bool`

改任务名称（用户 2026-10-06："任务名非必需，可随时修改"）。

返回是否真的改了（名称没变/任务不存在返回 ``False``，调用方据此
决定要不要提示/刷新）。空名字的回落是**两级**（用户 2026-10-06
「没填写可以用上传的 pdf 名称」＋「名称可以有默认」）：

1. 源文件名（``source_path`` 的 stem）——有 PDF 时用它的名字；
2. 都没有 ⇒ ``任务#<任务号>``，与 :meth:`create_task` 的默认口径
   一致，不留空名字在列表里（空名会让列表那一格空白，扫不出来）。

⚠️ 走 :meth:`_save_tasks_index`（临时文件 + ``os.replace``），别直接
写 ``tasks.json``：那是列表页每次刷新都要读的索引，中途被读会拿到
半截内容。

##### `delete_task(task_id: str) -> bool`

删除任务及其中间产物，返回是否真的删掉。

⚠️ 顺序是「**先删目录、成功才删索引**」：反过来的话目录一旦被占用
没删掉、索引却先没了，任务目录就变成没人认领的孤儿，用户还看不见。

⚠️ Windows 上 PDF 被后台渲染线程打开时 ``rmtree`` 抛 PermissionError，
原先 ``ignore_errors=True`` 会让它**静默残留**——列表里显示已删除，
磁盘上目录还在。这里重试若干次再判定失败，失败时保留任务让用户重试。

⚠️ 删除**不回收任务号**（用户 2026-10-16：「任务序号保留占用」）：删掉
0020 之后下一个新建的是 0021。所以这里在抹掉记录之前先把水位抬到该号
（见 :meth:`_bump_max_allocated`）——**光靠索引与目录做不到**，删除正是
把这两个来源同时抹掉的那个动作。

---

## `desktop.store.tasks.scheduling`

源码：[`desktop/store/tasks/scheduling.py`](../../desktop/store/tasks/scheduling.py)

可选步骤开关、状态机装配与"最近的 boxes.json"查询。

从 ``desktop/store/tasks.py`` 拆出（2026-11-22）：顺序/跳过由
``desktop.steps.scheduler.Scheduler`` 决定，这里只把本任务的开关表喂给它。

### `class TaskSchedulerMixin(TaskMixinBase)`

可选步骤开关与本任务状态机的查询面。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `step_enabled(task_id: str, step: str) -> bool` | 某个**可选步骤**的用户开关（``drafts/<步骤>.json`` 的 ``enabled``）。 |
| `scheduler_flags(task_id: str, imposition_active: bool=False) -> dict[str, bool]` | 本任务传给状态机的条件开关表（key = 可选步骤 key）。 |
| `task_scheduler(task_id: str, imposition_active: bool=False)` | 本任务的**状态机**（``Scheduler``）——"下一步跑谁 / 能不能跑 / 跳谁" |
| `nearest_boxes_path(task_id: str, node_id: str \| None, imposition_active: bool=False) -> Path \| None` | 当前节点**沿流程往前最近的** ``boxes.json`` 路径（没有则 ``None``）。 |
| `upstream_extract_zoom(task_id: str, node_id: str \| None, imposition_active: bool=False) -> float \| None` | 当前节点沿 ``pages`` 供给链**往前**找最近的「提取图片」节点，返回 |

##### `step_enabled(task_id: str, step: str) -> bool`

某个**可选步骤**的用户开关（``drafts/<步骤>.json`` 的 ``enabled``）。
⚠️ 这是"条件开关"的**通用读法**：以前只有拼版有开关（读
``drafts/imposition.json`` 的 ``enabled``），`store.imposition_enabled`
与详情页的 ``imposition_active()`` 各读各的。再加一个可选步骤就要
第三份读法——现在统一走这里（同一文件、同一键，行为一字不变，
见 :meth:`scheduler_flags`）。

⚠️ 开关查询**永不抛错**：任务号非法/目录没了/文件坏了，一律当"没开"。
调用方（列表后台线程、状态机）不能因为一个开关读不出来就崩。

⚠️ 命中缓存的条件是**文件指纹没变**（mtime_ns + size）：这个方法在
第三步刷新时会被**每页**问一次（``imposition_effective`` 在里面），
每次都完整读 JSON 纯属白花；拨开关会重写该文件，指纹一变立刻失效。
文件不存在时**不缓存**（否则它后来被建出来会被旧结论挡住）。

##### `scheduler_flags(task_id: str, imposition_active: bool=False) -> dict[str, bool]`

本任务传给状态机的条件开关表（key = 可选步骤 key）。

⚠️ 键集合从 ``role == "optional"`` 派生（与
:data:`desktop.steps.scheduler.CONDITIONS` 同源），**不是手写表**：
以后加第二个可选步骤，这里的键自动多一个，调用方不用改。

⚠️ ``imposition`` 这一键**用调用方传进来的值覆盖**，不用
:meth:`step_enabled` 的读数——调用方传的是 ``imposition_effective()``
（= 在流程里 ＋ 开关两道闸），而 ``step_enabled`` 只读开关。
图里没有这一格时，拼版产物根本不存在，必须让状态机跳过它、
下游退回走去底色——只传开关会把流程指去一个空目录。

##### `task_scheduler(task_id: str, imposition_active: bool=False)`

本任务的**状态机**（``Scheduler``）——"下一步跑谁 / 能不能跑 / 跳谁"
的唯一入口。

⚠️ 这是"后端按图驱动"的查询面：调用方不该再自己拼
``STAGES`` / ``SUPPLIERS`` 的静态知识去推断顺序或可运行性，一律问它。
顺序来自本任务流程图（**节点**拓扑序，B 方案后同阶段可有多个节点各占
一个状态单元，见 :meth:`~desktop.steps.scheduler.Scheduler.nodes`），跳过看
:meth:`scheduler_flags`（可选步骤的开关表，键从 spec 派生）。

与 :meth:`stage_input` 的分工：那个回答**"去哪个目录取产物"**，
这个回答**"什么时候该跑、还差什么"**。

##### `nearest_boxes_path(task_id: str, node_id: str | None, imposition_active: bool=False) -> Path | None`

当前节点**沿流程往前最近的** ``boxes.json`` 路径（没有则 ``None``）。

用户 2026-10-25 口径：去底色合并左右裁图阈值时，要用「执行链上面当前
去底色节点之前最近的 detect 节点」写出的提交计划，而不是靠文件名猜
占位/左右归属。

``boxes`` 不是 rembg 声明的输入端口（它只吃 ``pages``），所以不能走
:meth:`node_input`（那会因为没有声明而返回 ``None``）——这里直接问
流程图：最近产出 ``boxes`` 的节点是谁，再取它的端口落点。

##### `upstream_extract_zoom(task_id: str, node_id: str | None, imposition_active: bool=False) -> float | None`

当前节点沿 ``pages`` 供给链**往前**找最近的「提取图片」节点，返回
它的提取倍数（zoom）；找不到返回 ``None``。

用户 2026-12-01 口径：**取样倍率是相对原图说的**——上游「提取图片」
zoom >= 2 时图已经放大过，等于提取时**隐式指定了取样倍率 1**，此时
去底色的取样倍率锁定为 1、面板不可再设置。zoom < 2 或流程里没有
extract（入口图片直连）时返回 ``None``，取样倍率由面板自由控制。

走法与 :meth:`nearest_boxes_path` 同理：``pages`` 的供给方沿图回溯
（detect → extract 也算，提取的图经过检测裁图仍是 zoom 产出的）；
``node_supplier`` 的静态兜底会返回**阶段名**而不是节点 id，也要认。

---

## `desktop.store.ui_state`

源码：[`desktop/store/ui_state.py`](../../desktop/store/ui_state.py)

界面状态（``ui.json``）：与"用户上次看到哪"有关的小状态，分两层记。

**任务级**——``tasks/<任务号>/ui.json``（删除任务即清掉）：

    {"last_stage": "rembg",                     # 上次在这个任务里停留的步骤 key
     "yolo_export_name": "b1",                  # 「导出YOLO标注」上次填的名称/前缀
     "yolo_export_dir": "D:/…/bookcontent",     # 同上，上次选的导出目录
     "detect_mode": "manual",                   # 「识别版框」方式（任务级参数）
     "detect_reuse_prev": true}                 # 人工标注：自动沿用上一页标注

**为什么记 key 而不是下标**：流程里的步骤会增减（「图片拼版」虚线节点就是
条件出现的可选步骤），下标一旦错位就会把用户送到**另一个**步骤去；key 是按
语义匹配的，步骤没了自然"匹配不上"，调用方据此回落第一步。

key 取自 ``desktop.store.tasks``：``STAGES`` 里的一项，或伪步骤
``IMPOSITION_STAGE``（"imposition"）。

**全局**——数据根目录下的 ``ui.json``（跨任务共享，只一项）：

    {"last_task": "0012", "source_hash": "…"}

记录「上次进入的任务」。⚠️ **当前不作为启动入口**（用户 2026-10-06 改口径：
启动一律停在任务列表页，不再自动跳回上次任务详情）。仍然照写，是给"一键回到
上次任务"这类显式入口留的底子——真要加回入口不必重造记录。``source_hash``
是防撞号的：任务号**顺序复用**（删掉 0012 再新建，新任务也叫 0012），指纹
对不上说明这个号已经是别的任务。

⚠️ 只做「读—写」，不碰 Qt。

### 模块常量

| 名称 | 值 |
| --- | --- |
| YOLO_EXPORT_DIR_KEY | `"yolo_export_dir"` |
| YOLO_EXPORT_NAME_KEY | `"yolo_export_name"` |
| DETECT_MODE_KEY | `"detect_mode"` |
| DETECT_REUSE_PREV_KEY | `"detect_reuse_prev"` |

### `class UIStateMixin`

``ui.json`` 的读写（任务级 + 全局）。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `app_ui_path() -> Path` | 全局界面状态文件：数据根目录下的 ``ui.json``（跨任务共享）。 |
| `load_last_task() -> dict \| None` | 上次停留的任务记录 ``{"id":…, "source_hash":…}``；没有/写坏返回 None。 |
| `save_last_task(task_id: str) -> bool` | 记录「上次停留的任务」（供将来的显式"回到上次任务"入口用）。 |
| `ui_state_path(task_id: str) -> Path` | 任务界面状态文件：``tasks/<任务号>/ui.json``。 |
| `load_last_stage(task_id: str) -> str \| None` | 上次停留的步骤 key；没有记录/格式不对返回 None。 |
| `load_last_node(task_id: str) -> str \| None` | 上次停留的**节点实例** id（B 方案，2026-10-17）；没记录返回 None。 |
| `save_last_stage(task_id: str, stage: str, node_id: str \| None=None) -> bool` | 记录上次停留的步骤 key（可带节点实例 id），返回是否真的写了。 |
| `load_yolo_export_state(task_id: str) -> dict` | 本任务上次导出 YOLO 数据集时填的 ``{"name": …, "directory": …}``。 |
| `save_yolo_export_state(task_id: str, name: str, directory: str) -> bool` | 记住本任务这次导出的名称与目录，返回是否真的写了。 |
| `load_detect_mode(task_id: str) -> str \| None` | 本任务「识别版框」方式（``"auto"`` / ``"manual"``）；**没设过**返回 ``None``。 |
| `save_detect_mode(task_id: str, mode: str) -> bool` | 记住本任务「识别版框」方式，返回是否真的写了。 |
| `load_detect_reuse_prev(task_id: str) -> bool \| None` | 本任务「自动使用上一个版框标注」的上次选择；**没设过**返回 ``None``。 |
| `save_detect_reuse_prev(task_id: str, value: bool) -> bool` | 记住本任务「自动使用上一个版框标注」的选择，返回是否真的写了。 |

##### `load_last_task() -> dict | None`

上次停留的任务记录 ``{"id":…, "source_hash":…}``；没有/写坏返回 None。

⚠️ **启动已不再自动跳回上次任务**（用户 2026-10-06），本方法只服务于
「一键回到上次任务」这类**显式**入口。将来加那个入口时，用它拿到记录
后**必须**用 ``get_task`` + 指纹比对确认"这个号还是当初那个任务"
（见模块注释的防撞号说明），不能只看 id 就往里跳。

##### `save_last_task(task_id: str) -> bool`

记录「上次停留的任务」（供将来的显式"回到上次任务"入口用）。

只在任务真实存在时写（不给不存在的任务留指针）；指纹一并入库，
见 :meth:`load_last_task`。

##### `load_last_node(task_id: str) -> str | None`

上次停留的**节点实例** id（B 方案，2026-10-17）；没记录返回 None。

同一步骤有多个节点时，"上次停在哪一步"不足以回到原位——两个「图片
去底色」节点共用一个步骤 key，只按 step 恢复会稳定回到主节点。

##### `save_last_stage(task_id: str, stage: str, node_id: str | None=None) -> bool`

记录上次停留的步骤 key（可带节点实例 id），返回是否真的写了。

任务目录已删除时跳过（与 ``save_pages``/``save_imposition_doc``
同一条规矩：不把已删任务重新创建出来）。文件里只覆盖 ``last_stage``
/ ``last_node`` 两项，将来加别的界面状态互不影响。

##### `load_yolo_export_state(task_id: str) -> dict`

本任务上次导出 YOLO 数据集时填的 ``{"name": …, "directory": …}``。

用户 2026-10-16：「导出目录，和前缀都要保存下来，跟任务绑定」——同一
本书导多批（换前缀、汇进同一个数据集根）时不必每次重填。两个键总是
存在，没记过就是空串（调用方据此回落自己的默认值），省得每处判 None。
与 ``last_stage`` 同放 ``tasks/<id>/ui.json``：删任务即随之清掉。

##### `save_yolo_export_state(task_id: str, name: str, directory: str) -> bool`

记住本任务这次导出的名称与目录，返回是否真的写了。

与 :meth:`save_last_stage` 同规矩：任务目录没了就不写（不把已删任务
重新创建出来），且只覆盖自己那两项、不动 ``last_stage``。

##### `load_detect_mode(task_id: str) -> str | None`

本任务「识别版框」方式（``"auto"`` / ``"manual"``）；**没设过**返回 ``None``。

``None`` 与 ``"auto"`` 必须分开：``"auto"`` 是"用户明确选了自动识别"，
``None`` 是"这个任务还没设过"——后者交给暂存/历史/内置默认去决定，
不能一律当成自动（否则老任务升级上来会丢掉历史里的选择）。

---

## `desktop.ui.check_group`

源码：[`desktop/ui/check_group.py`](../../desktop/ui/check_group.py)

一组「复选框外观、单选语义」的选项（创建任务页的**任务类型**用它）。

用户 2026-11-17：

    「任务类型，不要使用胶囊，而是 Checkbox 样式框，但是是单选，分别是
     常规任务/聚合任务，后续还可以加其他任务」

所以这里刻意**不是** :class:`~desktop.ui.segmented_toggle.SegmentedToggle`
（那个是胶囊滑块，给"同一视图换形态"用的），而是真的 ``CheckBox``：

- 外观＝qfluentwidgets 的 ``CheckBox``（方框 + 勾），选中项文字加粗，一眼看得出
  勾在哪一个；
- 语义＝**单选**：勾一个，别的自动灭；**点掉当前唯一勾选不生效**（恒有一个被
  选中，与「聚合任务起始节点」同一条纪律——界面不能出现"什么都没选"）；
- 只有用户点击才发 ``current_changed``；``set_current`` 是程序化切换、不发信号
  （否则"回流刷新选中项"会自我递归，同 ``SegmentedToggle``）；
- **加新类型**＝调用方在选项表里多给一项（:meth:`add_item` 也支持运行时追加），
  这里不含任何"任务"专属知识。

### `class CheckBoxGroup(QWidget)`

复选框外观、单选语义的一组选项。

``items`` 为 ``[(键, 文案), ...]``，默认选中第一项。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(items: Sequence[Sequence[str]], parent=None)` | — |
| `current() -> str` | 当前选中的键。 |
| `keys() -> list[str]` | 全部选项的键，顺序即摆放顺序。 |
| `box(key: str) -> CheckBox \| None` | 取某一项的复选框（设置 tooltip / 判状态用）。 |
| `set_current(key: str) -> None` | 程序化切换选中项，**不发** ``current_changed``。 |
| `add_item(key: str, text: str) -> CheckBox` | 追加一个选项（运行时加新类型用），返回它的复选框。 |

---

## `desktop.ui.color_picker`

源码：[`desktop/ui/color_picker.py`](../../desktop/ui/color_picker.py)

文字颜色选择器：触发器按钮 + 弹出面板（内置常用色块 + 完整取色）。

用户 2026-10-01 定的三件事（图片编辑 → 文字工具）：

1. **常用色块搬进面板里**——原来 6 个色块散在选项行上，既挤、又和"颜色"这个
   概念分了家；现在统一收进选择器，选项行只留一个颜色按钮；
2. 选择器要**好看**：当前色预览、饱和度/明度方块、色相条、常用色、十六进制
   输入，全部走 ``desktop.ui.theme`` 的令牌，跟其它界面同一套配色；
3. 任意色仍要能取（色相/明度方块 + 十六进制可输入）。

为什么不用 qfluentwidgets 的 ``ColorPickerButton``
--------------------------------------------------
- 它把常用色块留在**外面**（本需求正是要收进去）；
- 它开的是 488×696 的遮罩大对话框 ``ColorDialog``，而且本应用**不加载 .qm
  翻译**，里面全是英文 ``OK`` / ``Cancel`` / ``Edit Color``，与全中文界面不搭。

⚠️ 面板里所有可点控件都是 ``NoFocus``：选项行一旦抢走键盘焦点，画布上正在
就地编辑的文字块就丢焦点、光标消失（用户 2026-10-01 报的"字号不生效"根因
就是焦点被抢）。触发器在面板关闭时补发 ``panelClosed``，宿主据此把焦点还给
文字块，接着打字不中断。

### 模块常量

| 名称 | 值 |
| --- | --- |
| SWATCH_SIZE | `30` |
| PANEL_WIDTH | `268` |

### `class SwatchButton(QAbstractButton)`

面板里的预设色块：圆角方块，悬停描边、选中打勾。

底色描边是必需的：白粉/浅色块压在白色面板上，没有描边就"不存在"。
打勾颜色按底色明度自适应（亮底用墨色、暗底用白色），任何色都看得清。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(color: QColor, name: str='', parent=None)` | — |
| `color() -> QColor` | 这个色块代表的颜色。 |
| `is_selected() -> bool` | 当前是否被标为"选中的那一个"。 |
| `set_selected(selected: bool) -> None` | — |
| `enterEvent(event) -> None` | Qt 事件覆写：鼠标移入时进入高亮态。 |
| `leaveEvent(event) -> None` | Qt 事件覆写：鼠标移出时恢复常态。 |
| `paintEvent(event) -> None` | Qt 事件覆写：自绘控件外观（本项目控件不走样式表）。 |

### `class ColorArea(QWidget)`

饱和度 / 明度方块：横轴 = 饱和度（左灰右艳），纵轴 = 明度（上亮下暗）。

底色用**三层渐变**叠出来（纯色相 → 白到透明 → 透明到黑），而不是逐像素
算 HSV：200×120 的方块逐像素在 Python 里要几十毫秒，拖动色相条时会卡。
渐变结果按 (尺寸, 色相) 缓存，拖动游标时一次都不用重画。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(parent=None)` | — |
| `set_hsv(hue: float, sat: float, val: float) -> None` | 程序化同步（不发 ``picked``）。 |
| `paintEvent(event) -> None` | Qt 事件覆写：自绘控件外观（本项目控件不走样式表）。 |
| `mousePressEvent(event) -> None` | Qt 事件覆写：按下（选中 / 开始拖拽或绘制）。 |
| `mouseMoveEvent(event) -> None` | Qt 事件覆写：移动（拖拽 / 缩放中的实时更新）。 |

### `class HueBar(QWidget)`

色相条：0~359 的彩虹渐变，拖动/点击改色相。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(parent=None)` | — |
| `set_hue(hue: float) -> None` | 程序化同步（不发 ``picked``）。 |
| `paintEvent(event) -> None` | Qt 事件覆写：自绘控件外观（本项目控件不走样式表）。 |
| `mousePressEvent(event) -> None` | Qt 事件覆写：按下（选中 / 开始拖拽或绘制）。 |
| `mouseMoveEvent(event) -> None` | Qt 事件覆写：移动（拖拽 / 缩放中的实时更新）。 |

### `class ColorPickerPopup(QWidget)`

颜色面板（弹出层）：当前色 + 明度/饱和度方块 + 色相条 + 常用色 + 十六进制。

⚠️ 自己开一个 ``Qt.Popup`` 顶层窗口，而不是用 ``RoundMenu``：面板里有可
输入的 ``QLineEdit``，塞进 QMenu 里键盘事件会被菜单抢走，十六进制根本没法
敲。``Qt.Popup`` 自带"点外面就关"的语义，正是要的。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(color: QColor, swatches: Iterable=(), parent=None)` | — |
| `color() -> QColor` | 面板当前颜色。 |
| `set_color(color: QColor, notify: bool=False) -> None` | 程序化设色（不发 ``colorChanged`` 除非 ``notify``）。 |
| `hideEvent(event) -> None` | Qt 事件覆写：隐藏时收尾。 |

### `class ColorPickerButton(QAbstractButton)`

文字颜色触发器：色点 + 十六进制 + 下拉箭头；点开弹出颜色面板。

自带绘制（不走 qfluentwidgets 的 ``ColorPickerButton``）：那个是个 96×32
的纯色块，看不出当前色值，也不带下拉指示。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(color: QColor, swatches: Iterable=(), title: str='文字颜色', parent=None)` | — |
| `color() -> QColor` | 当前颜色。 |
| `set_color(color: QColor, notify: bool=False) -> None` | 程序化设色（同步面板，不发信号除非 ``notify``）。 |
| `popup() -> ColorPickerPopup \| None` | 当前面板（没开过/已销毁则 None）——自测用。 |
| `sizeHint() -> QSize` | Qt 覆写：建议尺寸。 |
| `minimumSizeHint() -> QSize` | Qt 覆写：最小建议尺寸。 |
| `enterEvent(event) -> None` | Qt 事件覆写：鼠标移入时进入高亮态。 |
| `leaveEvent(event) -> None` | Qt 事件覆写：鼠标移出时恢复常态。 |
| `paintEvent(event) -> None` | Qt 事件覆写：自绘控件外观（本项目控件不走样式表）。 |

---

## `desktop.ui.confirm_dialog`

源码：[`desktop/ui/confirm_dialog.py`](../../desktop/ui/confirm_dialog.py)

通用「真窗口」确认框：一点就响的那类弹窗的正确底座。

⚠️ **不要用 qfluentwidgets 的 ``MessageBox`` / ``MessageBoxBase``**：它们的
``MaskDialogBase`` 会 ``setWindowFlags(Qt.FramelessWindowHint)``，把窗口降级成
``Qt::Widget``——弹窗于是变成主窗口里的**子控件遮罩层**（``isWindow() == False``），
不是窗口，就没有"模态窗口"该有的激活与焦点语义。实机表现（2026-10-26 拼版批量
删除、2026-11-15 PDF 排版删除图片，两次都是这个坑）：点「确定」不生效、电脑
"当当当"响。

本类用真正的 ``QDialog``（``exec()`` → 真窗口 + 应用模态），并带三条"别响"的防线：

1. :meth:`_force_front` —— 上屏后隔一帧再抢前台（原生 ``SetForegroundWindow``）。
   ``activateWindow()`` 只在弹窗"不在任何按钮/菜单的 release 链里创建"时可靠，
   而确认框几乎总是被点击触发的，隔一帧成功率明显更高；
2. :meth:`eventFilter` —— 弹出后 ``ARM_MS`` 内吞掉**落在弹窗上**的点击，挡连点
   穿透（否则连点的第二下会替用户按到「确定」/「取消」）；
3. :class:`~desktop.ui.modal_quiet.HostClickMute` —— 弹窗期间落在**宿主窗口**上的
   点击连声音一起吞掉。Qt 对被模态阻塞窗口的点击一律 ``QApplication::beep()``
   （Windows 上就是"当"），用户连点时最常命中的就是这一条。

用法（与 qfluent ``MessageBox`` 的形状基本一致，替换时只改构造那几行）::

    dialog = ConfirmDialog("删除当前图片", "确定删除吗？", self.window())
    dialog.yesButton.setText("删除")
    if dialog.exec():
        ...

要在正文下方塞自定义内容（逐页清单之类）就往 ``dialog.body`` 里 ``addWidget``，
然后调一次 :meth:`fit_height` 重算高度。

要**强调其中某个词**（文件名、任务名）就传 ``rich=True`` 并用 ``<font color=…>``
包起来（见任务列表页的导入查重框）：宽度是钉死的、正文折行，长文件名只会让
弹窗**变高**，不会像 qfluent ``Dialog`` 那样把窗口撑到屏幕外。

### 模块常量

| 名称 | 值 |
| --- | --- |
| DIALOG_W | `440` |
| ARM_MS | `150` |

### `class ConfirmDialog(QDialog)`

标题 + 正文（折行）+ 可选自定义区 + 「取消 / 确定」两按钮。

点「确定」= ``accept()``（``exec()`` 返回真），点「取消」/Esc = ``reject()``。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(title: str, content: str, parent=None, *, width: int=DIALOG_W, yes_text: str='确定', cancel_text: str='取消', rich: bool=False)` | — |
| `fit_height() -> None` | 宽度已钉死，高度按**折行后的内容**收敛。 |
| `showEvent(event) -> None` | 显示时**显式置顶并激活**，同时布好两道"别响"的防线。 |
| `hideEvent(event) -> None` | 关掉/掩掉就撤掉两道防线（幂等）。 |
| `eventFilter(obj, event) -> bool` | 弹出后 ``ARM_MS`` 内吞掉落在本弹窗上的鼠标点击。 |

##### `fit_height() -> None`

宽度已钉死，高度按**折行后的内容**收敛。

⚠️ 不能用 ``adjustSize()``：它按 ``sizeHint()`` 同时改宽高，会把
"固定宽度"重新算成正文的自然宽度，宽度约束就丢了。这里只取
"在这个宽度下折行需要多高"——``totalHeightForWidth`` 已含布局外边距。

##### `showEvent(event) -> None`

显示时**显式置顶并激活**，同时布好两道"别响"的防线。

父窗口通常是 qframelesswindow 的无边框主窗口，个别情况下（远程桌面、
多屏、窗口刚从最小化恢复、弹窗恰好在按钮/菜单的 release 处理链里创建）
系统不会把新弹窗提到最前——那就等着"当当"响了。

##### `eventFilter(obj, event) -> bool`

弹出后 ``ARM_MS`` 内吞掉落在本弹窗上的鼠标点击。

⚠️ 只吞**落在本弹窗**（含子控件）的事件：落在弹窗外的点击由
``HostClickMute`` 处理，别在这里抢——吞错了用户会以为"点不动"。

---

## `desktop.ui.expose_repaint`

源码：[`desktop/ui/expose_repaint.py`](../../desktop/ui/expose_repaint.py)

QTBUG-135335 的兜底：宿主窗口 expose 之后**强制标脏重绘一次**。

上游 bug（不是我们的代码问题）
------------------------------
`QTBUG-135335 Qt widgets don't always repaint in response to expose events`
（报告人 Vlad Zahorodnii / KWin，指派 Tor Arne Vestbø，**影响版本仅 6.10**，
状态 ``Reported``，无修复版本，更新于 2025-11-21）：

    QtWayland QPA 依赖一个假设：窗口需要新内容时发 expose，客户端就会重绘。
    但 widget 程序里常常相反——QPA 发了 expose，``QWidgetRepaintManager``
    **直接把请求丢掉**（哪怕窗口尺寸已经变了）。

对我们的现象来说这正是那根钉子：临时窗（图片预览）盖住宿主再关掉时，合成器把
宿主从 "suspended" 放回 "resumed"、QtWayland 也就发一条 expose 要求出新的帧；
可 QWidgetRepaintManager 认为"尺寸没变、没什么要画的" ⇒ **整页永远停在最后一帧**。
而输入与逻辑完全不受影响（点击照收、状态照变、点图片还能再弹一次），Python 栈上
也什么都看不到——就是我们追了一整天的那份现场。

兜底做法
--------
在宿主 ``QWindow`` 上拦 ``Expose``；**只看"未暴露 → 暴露"这一刻**，替它调一次
``QWidget.update()``——把重绘引回 Qt 认可的脏区路径，repaint manager 不会丢。
平时移动/缩放的 expose 不动，避免多余整窗重绘（也就不会有闪）。

⚠️ 只在原生 Wayland 上装：xcb 下没有这个 bug（用户实测：同一份代码
``QT_QPA_PLATFORM=xcb`` 完全正常），Linux 现在默认就走 xcb（见
``desktop/ui/qt_platform.py``）。这条是给"显式想留在原生 Wayland"的人兜底的。

### 模块常量

| 名称 | 值 |
| --- | --- |
| LOG_EVERY_S | `2.0` |

### `class ExposeRepaintFilter(QObject)`

挂在宿主 ``QWindow`` 上：expose 后按需补一次 ``update()``。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(window) -> None` | ``window`` 须是已上屏的顶层控件（``windowHandle()`` 非空）。 |
| `eventFilter(obj, event) -> bool` | Qt 事件过滤器。 |

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `should_repaint(was_exposed: bool, now_exposed: bool) -> bool` | 要不要补一次整窗重绘：**只在"未暴露 → 暴露"这一跳**。 |
| `install(window) -> 'ExposeRepaintFilter \| None'` | 给宿主窗口装上兜底（幂等；非原生 Wayland 返回 ``None`` 不装）。 |

#### `should_repaint(was_exposed: bool, now_exposed: bool) -> bool`

要不要补一次整窗重绘：**只在"未暴露 → 暴露"这一跳**。

其余情况（一直暴露、转为未暴露）都不补：前者不该多画，后者画了也看不见。

#### `install(window) -> 'ExposeRepaintFilter | None'`

给宿主窗口装上兜底（幂等；非原生 Wayland 返回 ``None`` 不装）。

为什么挑平台：这个 bug 只在原生 Wayland 的 widget 程序上观察到；xcb/Windows/
macOS 装了只会多一次无害的 ``update()``，没必要。

---

## `desktop.ui.font_setup`

源码：[`desktop/ui/font_setup.py`](../../desktop/ui/font_setup.py)

缺中文字体时的启动引导：体检 → 一键从软件源安装 → 失败给手装命令。

为什么必须是"阻塞式引导"而不是一句 warning：缺中文字体时 PDF 里的标题、
页码会静默退回 Helvetica，检测框标注退回 ASCII 的 ``L``/``R``/``U``——
**产物已经错了，而流程一路绿灯**。与其让用户加工到第四步才发现汉字是方块，
不如在进门前把话说清楚。

分工严格遵守分层：

- 「有没有字体、该装哪个包、失败算网络还是权限」全部在
  ``utils.font_setup``（纯标准库，可自测、可命令行复用）；
- 本模块只管 **Qt 外壳**：体检结果要不要弹窗、按钮状态、流式日志、用户勾选
  "以后不提示"。判断逻辑一行都不在这里。

线程：安装要跑 apt/dnf 并可能弹系统的 pkexec 授权框，必须进子线程，
否则界面卡死；日志与结果都通过 **绑到本对话框方法**的信号回到主线程
（跨线程自动排队，不需要 connect_queued 中继——接收者是主线程的 QObject）。

### 模块常量

| 名称 | 值 |
| --- | --- |
| SKIP_ENV | `"GUJI_SKIP_FONT_CHECK"` |
| _SETTINGS_KEY | `"fontCheck/skip"` |
| _MONO_FONT | `"Consolas, 'Courier New', monospace"` |

### `class FontInstallWorker(QThread)`

子线程里跑 `install_cjk_fonts`，把输出逐行抛回主线程。

单独一个类的原因：`utils.font_setup.install_cjk_fonts` 里会有 pkexec
授权框阻塞十几秒到几分钟（`fonts-noto-cjk` 有上百 MB），放进主线程会
直接把窗口画成"未响应"。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(packages=None, parent=None)` | — |
| `run() -> None` | — |

### `class FontFixDialog(QDialog)`

缺字体引导框：自动安装 / 复制手装命令 / 暂时跳过。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(plan, parent=None)` | plan 是 `utils.font_setup.install_plan()` 的候选（可能为空 = 无法自动装）。 |
| `closeEvent(event) -> None` | 关窗前先停掉还在跑的安装线程，避免子进程变成孤儿。 |
| `installed() -> bool` | 本次会话里是否真的装上了中文字体。 |

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `font_check_suppressed() -> bool` | 用户是否勾过「不再提示」。 |
| `reset_font_check() -> None` | 清掉「不再提示」，下次启动重新体检（自测 / 排错用）。 |
| `ensure_cjk_fonts(parent=None) -> bool` | 启动体检：没有中文字体就弹引导框。 |

#### `ensure_cjk_fonts(parent=None) -> bool`

启动体检：没有中文字体就弹引导框。

正常情况（Windows、装了中文字体的 Linux）会**立刻静默返回 True**；
``GUJI_SKIP_FONT_CHECK=1`` 可整体跳过（打包冒烟与 GUI 自测）。

---

## `desktop.ui.fonts`

源码：[`desktop/ui/fonts.py`](../../desktop/ui/fonts.py)

界面字体：统一的字体族解析与构造，以及「文字工具」的可选字体清单。

从 `desktop/ui/widgets.py` 拆出（见 docs/dev/refactor-modularity.md §3.B）。
`ui_font` 跟「控件」没什么关系，却被日志面板、分段开关等多处共用；留在
widgets 里会让 `segmented_toggle` 反向 import widgets，形成循环导入。

### 模块常量

| 名称 | 值 |
| --- | --- |
| _FONT_FAMILY | `None` |
| _TEXT_FONTS_CACHE | `None` |

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `ui_font(size: int=T.SIZE_BODY, bold: bool=False) -> QFont` | 统一的界面字体（族名 + 像素字号）。 |
| `text_font_families(refresh: bool=False) -> list[str]` | 文字工具可选字体：**中文字体在前**，其后是几个常用西文字体。 |

#### `ui_font(size: int=T.SIZE_BODY, bold: bool=False) -> QFont`

统一的界面字体（族名 + 像素字号）。

族名走 ``resolve_font_family()`` 解析出的系统实际字体，与
``apply_app_style`` 给整个应用设置的字体保持一致；否则在没有
``Microsoft YaHei UI`` 的机器上，这些控件会各自回退到默认字体，
和应用其它文字对不上。

#### `text_font_families(refresh: bool=False) -> list[str]`

文字工具可选字体：**中文字体在前**，其后是几个常用西文字体。

⚠️ 离屏（``QT_QPA_PLATFORM=offscreen``）与精简镜像里 ``QFontDatabase``
可能是空的——此时退回 `utils.fonts` 的候选族名 + 西文常量，保证下拉不空、
控件可用；真实机器上取到的当然是系统里**实际装了**的字体。

结果缓存：逐个族查 ``writingSystems()`` 在 200+ 字体的机器上要 ~150ms，
而文字工具每次切换都会重建选项行。装了新字体想立刻看到就传 ``refresh``。

---

## `desktop.ui.help_dialog.document`

源码：[`desktop/ui/help_dialog/document.py`](../../desktop/ui/help_dialog/document.py)

拼装完整手册 HTML 并落盘（自 ``desktop/ui/help_dialog.py`` 拆出）。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `generate_manual_html(entry: str \| None=None) -> Path` | 把手册渲染成一个带分段开关的 HTML 文件（临时目录），返回其路径。 |
| `generate_static_manual(output_path: Path \| None=None) -> Path` | **构建期**把手册渲染成单个自包含 HTML（默认 ``desktop/static/manual.html``）。 |

#### `generate_manual_html(entry: str | None=None) -> Path`

把手册渲染成一个带分段开关的 HTML 文件（临时目录），返回其路径。

entry 为 ``MANUAL_ENTRIES`` 里的键，决定默认激活哪个标签页；
不传则激活第一项。**这是打包版用不到的老路**：打包版读
``docs/guide/manual.html``（见 ``generate_static_manual``），只有源码模式
（没有静态文件）才现渲染到这里。

⚠️ ``<base>`` 指向手册目录（带结尾斜杠）是图片能加载的唯一保证：
Markdown 里写的是 ``screenshots/guide/xxx.png`` 这样的相对路径，
而 HTML 落在临时目录，不设 base 就会相对临时目录解析成碎图。

#### `generate_static_manual(output_path: Path | None=None) -> Path`

**构建期**把手册渲染成单个自包含 HTML（默认 ``desktop/static/manual.html``）。

打包版点「用户手册」时直接打开这个文件：不渲染 md、不读截图、不写临时文件。
自包含（截图内联成 data URI）是硬要求——``docs/guide/`` 整目录**不进安装包**，
安装后既没有 md 也没有 screenshots，任何外部引用都会变成碎图。

⚠️ 源码模式下调用**务必传 ``output_path``**（写进待打包目录），别默认写到
``desktop/static/manual.html``——那个位置会被打包版优先打开，万一留在仓库里
容易让人以为改了 md 就生效（实际必须重新打包）。

---

## `desktop.ui.help_dialog.opener`

源码：[`desktop/ui/help_dialog/opener.py`](../../desktop/ui/help_dialog/opener.py)

把手册交给系统浏览器打开（自 ``desktop/ui/help_dialog.py`` 拆出）。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `open_manual(entry: str \| None=None) -> Path \| str` | 打开用户手册，返回被打开的 HTML 路径或在线地址。 |

#### `open_manual(entry: str | None=None) -> Path | str`

打开用户手册，返回被打开的 HTML 路径或在线地址。

**按模式分流**（见 ``prefer_online_manual``）：

- 打包版（frozen）：打开 ``MANUAL_URL``（GitHub Pages 上的手册页）。安装包
  不再携带约 11MB 的 ``manual.html``，手册随仓库更新；
- 开发模式：**一律现渲染**到临时目录，改完 md 立刻看到新内容，也不会被仓库
  里可能残留的旧静态文件顶掉。

返回路径/地址是为了调用方（或测试）能拿到产物做进一步处理。
打不开浏览器时不抛异常——界面上会弹一个带地址的提示框，用户可以手动打开。

⚠️ 不要给 URL 加 ``?v=<时间戳>`` 去防缓存：Windows 上最终还是要走系统 shell，
查询串会被当成路径的一部分。在线页面由 GitHub Pages 自己处理缓存。

---

## `desktop.ui.help_dialog.paths`

源码：[`desktop/ui/help_dialog/paths.py`](../../desktop/ui/help_dialog/paths.py)

手册目录、在线手册地址与模式判据（自 ``desktop/ui/help_dialog.py`` 拆出）。

### 模块常量

| 名称 | 值 |
| --- | --- |
| _HTML_PREFIX | `"guji_manual_"` |
| _KEEP_RECENT | `3` |
| MANUAL_URL | `"https://zunkun.github.io/gujitools/manual.html"` |
| STATIC_MANUAL_NAME | `"manual.html"` |

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `manual_dir() -> Path` | 手册目录（源码与打包两种模式下都可用）。 |
| `static_manual_path() -> Path` | 手册页面在站点/构建目录里的默认文件名（运行期不作为本地兜底）。 |
| `prefer_online_manual() -> bool` | 当前是否该直接打开**在线手册**（GitHub Pages）。 |

#### `manual_dir() -> Path`

手册目录（源码与打包两种模式下都可用）。

与 ``package_dir()`` 同源：源码模式下 ``desktop/`` 的上一级就是仓库根，
打包后数据文件由 ``guji.spec`` 的 ``gui_datas`` 落到 ``_internal/``，
``package_dir()`` 在 frozen 下返回 ``_MEIPASS/desktop``，再上一级同样是
资源根，因此 ``package_dir().parent / "docs" / "guide"`` 两种模式通用。

#### `prefer_online_manual() -> bool`

当前是否该直接打开**在线手册**（GitHub Pages）。

判据是**打包与否（frozen）**：打包版不再携带 manual.html（省约 11MB），
点「用户手册」直接用系统浏览器打开 ``MANUAL_URL``；开发模式仍现渲染
``docs/guide/*.md``，改完立刻能看到效果，也方便离线调试。

``GUJI_MANUAL_ONLINE=1`` / ``=0`` 可强制指定，供冒烟与自测用。

---

## `desktop.ui.help_dialog.script`

源码：[`desktop/ui/help_dialog/script.py`](../../desktop/ui/help_dialog/script.py)

手册页的内嵌 JS（自 ``desktop/ui/help_dialog.py`` 拆出）。

### 模块常量

| 名称 | 值 |
| --- | --- |
| _JS | `" (function () {   const tocNav = document.getElementById(…"` |

---

## `desktop.ui.icons`

源码：[`desktop/ui/icons.py`](../../desktop/ui/icons.py)

自定义矢量图标：补 qfluentwidgets 内置图标里没有的图形（带圆圈的问号）。

为什么不能直接继承 ``FluentIconBase`` 了事
----------------------------------------
``FluentIcon.path()`` 返回的是 **Qt 资源里的文件路径**
``:/qfluentwidgets/images/icons/Xxx_black.svg``，基类两条渲染链都靠
``path.endswith('.svg')`` 判断「是文件还是源码」：

* ``FluentIconBase.icon()``：只有 ``path.endswith('.svg') and color`` 时才包
  ``SvgIconEngine``，否则 ``QIcon(path)`` —— 把 SVG **源码字符串** 当文件名，
  得到一个空图标；
* ``FluentIconBase.render()``：只有 ``endswith('.svg')`` 时才 ``drawSvgIcon``
  （内存渲染），否则同样按文件走 ``QIcon(path).pixmap()``。

所以自绘 SVG 必须 **两个方法都重写**：只重写 ``icon()`` 的话，按钮自绘走的是
``paintEvent → _drawIcon → render()``，而 ``PushButton.paintEvent`` 在
``icon().isNull()`` 时直接 return，结果就是「只剩文字、图标不见了」。

几何
----
24×24 视图，外圈直径与内置 ``INFO`` 图标一致（几乎满幅，r=10、描边 1.6），
问号高度 ~12（与 INFO 里 ``i`` 的高度相当），整体上下居中，不出现内置
``HELP`` / ``QUESTION`` 那种被裁到边框上的偏移。

### 模块常量

| 名称 | 值 |
| --- | --- |
| QUESTION_CIRCLE | `"<svg xmlns="http://www.w3.org/2000/svg" width="24" height…"` |
| SCAN_TEXT_BOX | `"<svg xmlns="http://www.w3.org/2000/svg" width="50" height…"` |
| PDF_FILE | `"<svg xmlns="http://www.w3.org/2000/svg" width="24" height…"` |

### `class SvgIcon(FluentIconBase)`

用**内存里的 SVG 源码**造图标（内置 FluentIcon 没有的图形）。

模板里用 ``{c}`` 占位颜色，由 ``getIconColor(theme)``（black/white）或
调用方显式给的 ``color`` 填入；深浅色主题自动跟随。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(template: str)` | — |
| `path(theme: Theme=Theme.AUTO) -> str` | 返回填好颜色的 SVG 源码（不是文件路径）。 |
| `icon(theme: Theme=Theme.AUTO, color: QColor \| str \| None=None) -> QIcon` | 包成 ``QIcon``：必须走 ``SvgIconEngine``，否则得到空图标。 |
| `render(painter, rect, theme: Theme=Theme.AUTO, indexes=None, **attributes) -> None` | 自绘入口（按钮/菜单走这条）：直接把源码交给 ``QSvgRenderer``。 |

### `class CustomIcon`

自定义图标集合：用法与 ``FluentIcon`` 一致（直接传给按钮等控件）。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `resolve_nav_icon(name: str)` | 按 ``nav_icon`` 的字符串取导航图标对象（壳层专用入口）。 |

#### `resolve_nav_icon(name: str)`

按 ``nav_icon`` 的字符串取导航图标对象（壳层专用入口）。

- ``"svg:名字"`` → :class:`CustomIcon` 里的自绘图（内置图标没有的图形，
  如检测版框的取景框）；
- 其它 → ``FluentIcon`` 的同名成员（历史行为，``spec.nav_icon`` 的注释
  与各步骤的取值都按这个写）。

名字不存在时**抛 AttributeError**——图标名是代码里写死的常量，写错了
应该在启动第一时间炸出来，而不是渲染出一列空导航。

---

## `desktop.ui.input_watch`

源码：[`desktop/ui/input_watch.py`](../../desktop/ui/input_watch.py)

盯住「主线程还活着、输入却被吞掉」的那一类假死。

为什么需要它（用户 2026-11-28「页面卡顿，python 也没有反应」）：
``utils.crash_log`` 的卡顿看门狗只能发现**主线程不转**。但实测到的另一种
假死是主线程照常转——心跳正常、单实例探活 10ms 应答、定时器照跑——用户却
点哪儿都没反应，日志里一个字都没有。这种场面**在 Python 栈上什么也看不到**：
执行权停在 Qt 的 C++ 事件循环里，从 Python 侧看就是"空闲"。

真正能被观测的是 Qt 自己的输入状态：

* ``QApplication.activeModalWidget()``：有模态窗在吃输入。最阴的一类是
  **它没能显示出来**（``isVisible()`` 为假，或几何落在所有屏幕之外）——
  用户看到的是"点了没反应"，而进程一切正常；
* ``activePopupWidget`` / ``mouseGrabber`` / ``keyboardGrabber``：谁攥着输入；
* **最后一次真实输入事件的时间**：有它才能区分两种完全不同的病因——
  「事件根本没送到进程」（窗口/合成器层）与「送到了被模态层吃掉」（Qt 层）。

⚠️ 只读快照，不改任何界面行为；写日志走 ``utils.crash_log.log``，同一状态
只报一次（状态变化或恢复时才再写），不会刷屏。

### 模块常量

| 名称 | 值 |
| --- | --- |
| QUIET_S | `45.0` |
| ALIVE_EVERY_S | `1800.0` |

### `class InputWatch(QObject)`

每 ``poll_ms`` 快照一次输入占用状态，异常写 ``[input]`` 日志。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(app: QApplication, poll_ms: int=1000) -> None` | — |
| `start() -> 'InputWatch'` | — |
| `stop() -> None` | — |
| `idle_seconds() -> float` | 距最近一次真实输入事件的秒数。 |
| `eventFilter(obj, event) -> bool` | Qt 事件过滤器。 |

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `install(app: QApplication, poll_ms: int=1000) -> InputWatch` | 装上（幂等：已装则复用）。 |

---

## `desktop.ui.log_throttle`

源码：[`desktop/ui/log_throttle.py`](../../desktop/ui/log_throttle.py)

日志合并器：把高频日志攒成**低频的一次 append**。

## 为什么需要它

执行阶段（detect/extract 逐页打印）会把几百上千行日志送到 ``log_view``。
每来一行就 ``append`` 一次 = 一次 QTextDocument 布局 + 一次
``LogPanel._refresh_bar``，而这些行往往在**同一轮事件循环**里到达 —— 主线程
就在这两件事上被拖住，界面看着就是"卡"（用户报的「检测版框执行过程中页面
卡顿」）。

把 N 行合并成**一次** ``append("\n".join(lines))`` 后，这 N 行只付一次文档
布局与一次状态条刷新；行数越多收益越大。

## 与进度合并的关系

⚠️ **不复用** ``runner._progress_ui_timer``：进度合并与日志合并是两条独立的
节流线，语义不同（进度要的是"最新值"，日志要的是"每一行都不丢"）。两条各
管各的，互不干扰。

## 契约

``target`` 只需满足"有 ``append(str)``"这一条 —— 本类**不认识** ``LogPanel``，
也不 import 任何页面层对象（守住 ``desktop/ui`` 的底座定位）。

### 模块常量

| 名称 | 值 |
| --- | --- |
| DEFAULT_INTERVAL_MS | `200` |
| DEFAULT_MAX_PENDING | `500` |

### `class LogCoalescer(QObject)`

把高频日志攒成低频的一次 append。

用法::

    logs = LogCoalescer(self.log_view)
    logs.append(line)       # 攒批（高频路径）
    logs.append_now(line)   # 先冲刷已有再立刻写（阶段起止那几行）
    logs.flush()            # 收尾强制落笔

⚠️ ``flush()`` 必须**收尾时调**（阶段结束 / 页面关闭）：攒批窗口里可能还压
着最后几行，不冲刷就会"日志少了一截"。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(target, interval_ms: int=DEFAULT_INTERVAL_MS, max_pending: int=DEFAULT_MAX_PENDING, parent: QObject \| None=None) -> None` | 绑定一个"有 ``append(str)``"的目标控件（通常是 ``QTextEdit``）。 |
| `append(line: str) -> None` | 攒批一行（高频路径：以攒批窗口为粒度落笔）。 |
| `append_now(line: str) -> None` | 立刻写一行：先把压着的攒批冲刷掉，再写这一行。 |
| `flush() -> None` | 把压着的行**一次**写完（幂等：没有待写行就什么也不做）。 |
| `pending() -> int` | 待写行数（自测用）。 |

##### `append_now(line: str) -> None`

立刻写一行：先把压着的攒批冲刷掉，再写这一行。

用于"用户此刻最想立刻看到"的几行（阶段起止、"=== 开始执行 … ==="）。
⚠️ 冲刷与这一行**分两次 append**：``append_now`` 的语义就是"这一行不许
等窗口"，与攒批行挤在一起反而会让它跟着一起等。

---

## `desktop.ui.menu.about`

源码：[`desktop/ui/menu/about.py`](../../desktop/ui/menu/about.py)

「关于」弹窗（自 ``desktop/ui/menu.py`` 拆出）。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `open_about(window) -> None` | 「关于」：程序名 / 版本 / 数据目录 / 项目地址。 |

---

## `desktop.ui.menu.actions`

源码：[`desktop/ui/menu/actions.py`](../../desktop/ui/menu/actions.py)

菜单动作的转发与窗口退出（自 ``desktop/ui/menu.py`` 拆出）。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `open_quick_task(window) -> None` | 「快速任务」：选一个 PDF，**随即建任务**（不再进创建页填名称/流程）。 |
| `quit_app(window) -> None` | 「退出」：先收掉非模态子弹窗，再 ``window.close()``。 |

#### `open_quick_task(window) -> None`

「快速任务」：选一个 PDF，**随即建任务**（不再进创建页填名称/流程）。

用户 2026-10-16：「菜单 文件下新增，快速任务选项，导入PDF，直接创建任务」。

只做两件事——选文件、把路径交给 ``shell.quick_task()``；指纹/查重/建任务/
进详情全走列表页那条**既有**链路（``start_create``），本模块不碰业务。

⚠️ 用**原生** ``QFileDialog``（不设 ``DontUseNativeDialog``）——项目硬规则：
「资源管理器」指的是原生选择对话框。与 ``CreateTaskPanel._on_pick_pdf`` 同一款。
⚠️ 用户在对话框里按取消（返回空串）就**什么都不做**：尤其别当成"建一个
空壳任务"——那是创建页「PDF 可留空」那条路的语义，与"快速任务"正好相反。

#### `quit_app(window) -> None`

「退出」：先收掉非模态子弹窗，再 ``window.close()``。

⚠️⚠️ **不能用 ``QApplication.quit()``**：它只退事件循环、**不触发**
``closeEvent``，而 QProcess 子进程与后台线程的收尾全挂在
``MainWindow.closeEvent``（→ ``shell.shutdown_workers()``）这条链上；
绕过去就会出现 ``worker_host`` 里写的「QThread 运行中被析构 → Qt abort」。

---

## `desktop.ui.menu.constants`

源码：[`desktop/ui/menu/constants.py`](../../desktop/ui/menu/constants.py)

菜单文案、URL 与顶栏配色常量（自 ``desktop/ui/menu.py`` 拆出）。

### 模块常量

| 名称 | 值 |
| --- | --- |
| PROJECT_URL | `"https://github.com/zunkun/gujitools"` |
| DATA_PACKAGE_URL | `"https://github.com/zunkun/gujitrain/releases/tag/database"` |
| MENU_FILE | `"文件(&F)"` |
| MENU_EDIT | `"编辑(&E)"` |
| MENU_MODULES | `"独立功能(&S)"` |
| MENU_HELP | `"帮助(&H)"` |
| ACTION_DELETE_SELECTED | `"删除选中(&D)"` |
| ACTION_INSERT_IMAGES | `"插入图片(&I)"` |
| ACTION_DOWNLOAD_IMAGE | `"下载图片(&X)"` |
| ACTION_PRINT_IMAGE | `"打印图片(&P)"` |
| ACTION_CREATE_TASK | `"新建任务(&N)"` |
| ACTION_QUICK_TASK | `"快速任务(&Q)"` |
| QUICK_TASK_PICK_TITLE | `"选择 PDF/DjVu（快速任务）"` |
| ACTION_QUIT | `"退出(&X)"` |
| ACTION_MANUAL | `"帮助文档(&D)"` |
| ACTION_UPDATE | `"检查更新(&U)"` |
| NEW_VERSION_SUFFIX | `"　·　有新版本"` |
| ACTION_UPDATE_TOOLTIP | `"联网检查最新版本（直连 + 三个镜像，自动选最快的那条）"` |
| ACTION_UPDATE_BUSY | `"正在检查更新…"` |
| ACTION_UPDATE_DOWNLOADING | `"正在下载更新…"` |
| ACTION_DATA_PACKAGE | `"更新数据包(&M)"` |
| ACTION_DATA_PACKAGE_TOOLTIP | `"联网检查去底色模型（bookcontent）是否有新版本，可直接下载并在本机启用"` |
| ACTION_DATA_PACKAGE_BUSY | `"正在检查数据包…"` |
| ACTION_DATA_PACKAGE_DOWNLOADING | `"正在下载数据包…"` |
| ACTION_ABOUT | `"关于(&A)"` |
| BUTTON_OK | `"好的"` |
| BUTTON_DOWNLOAD | `"下载"` |
| BUTTON_BROWSER | `"前往下载页"` |
| BUTTON_CANCEL | `"取消"` |
| BUTTON_INSTALL | `"立即重启安装"` |
| BUTTON_LATER | `"稍后"` |
| BUTTON_OPEN_DIR | `"打开下载文件夹"` |
| BUTTON_RETRY | `"换条线路重试"` |
| RESULT_LATEST | `"latest"` |
| RESULT_NEWER | `"newer"` |
| TITLE_BAR_ROW_HEIGHT | `24` |

---

## `desktop.ui.menu.data_package`

源码：[`desktop/ui/menu/data_package.py`](../../desktop/ui/menu/data_package.py)

「去底色数据包」检查 + 下载控制器（自 ``desktop/ui/menu.py`` 拆出）。

### `class DataPackageController(QObject)`

「去底色数据包」检查 + 下载的编排者（与 :class:`UpdateController` 各管一摊）。

流程（用户 2026-10-16）：读权重仓库 ``database`` release 的 ``data.json`` →
与本机**已装版本**比大小（``utils.data_package``）→ 有新版弹「下载」提示 →
经最快线路**在程序内下载并启用**（文件保留发布名 ``bookcontent-v105.pt``，
由 ``bookcontent.version.json`` 决定哪一份生效）——而不是让用户自己去 GitHub
下。检查与下载都在子线程（``window.run_worker``），重入防护
（``_checking`` / ``_downloading``）与收尾幂等沿用 UpdateController。

⚠️ 例外（用户 2026-10-22）：本机**一份权重都没有**时，启动期那次静默检查
会**直接下载**（不再只挂个"有新版本"提示）——没有权重检测根本跑不起来。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(window, action: QAction, parent=None)` | — |
| `check() -> None` | 查一次数据包最新版：**先弹「正在检查」窗，再弹结果窗**。 |
| `check_silently(auto: bool=False) -> None` | **后台静默**检查一次（启动时自动跑）：不弹窗，有新版才挂菜单提示。 |

##### `check_silently(auto: bool=False) -> None`

**后台静默**检查一次（启动时自动跑）：不弹窗，有新版才挂菜单提示。

``auto``（用户 2026-11-02）：有新版时**自动下载并替换**（不弹进度窗），
由启动接线按设置页的「自动更新数据包」传入；默认 ``False`` 保持旧口径。

---

## `desktop.ui.menu.installer`

源码：[`desktop/ui/menu/installer.py`](../../desktop/ui/menu/installer.py)

启动下载好的安装器（自 ``desktop/ui/menu.py`` 拆出）。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `install_and_restart(window, pending) -> None` | 启动安装器（分离进程）后退出本程序，让安装器接管文件替换。 |

#### `install_and_restart(window, pending) -> None`

启动安装器（分离进程）后退出本程序，让安装器接管文件替换。

⚠️ 安装器是 **Inno Setup**（见 ``guji_setup.iss``）：不传静默参数——向导里
由用户自己点「下一步」，比程序替他决定稳；Inno 默认 ``CloseApplications``
会用 Restart Manager 处理仍占着 ``{app}`` 文件的进程（本程序正在退出，
交给它兜底）。
⚠️ 用**分离**进程（DETACHED_PROCESS | CREATE_NEW_PROCESS_GROUP）：本进程
退出、或用户在终端 Ctrl+C，都不会把安装器一起带走（同 yolo_service 的拉起）。

---

## `desktop.ui.menu.menus`

源码：[`desktop/ui/menu/menus.py`](../../desktop/ui/menu/menus.py)

四个顶级菜单的组装（自 ``desktop/ui/menu.py`` 拆出）。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `build_file_menu(bar: QMenuBar, window) -> QMenu` | 「文件」：新建任务 / 快速任务 / （分隔线）/ 退出。 |
| `build_edit_menu(bar: QMenuBar, window) -> QMenu` | 「编辑」：删除选中 / 插入图片 / 下载图片 / 打印图片（用户 2026-11-01）。 |
| `build_modules_menu(bar: QMenuBar, window) -> QMenu` | 「独立功能」：**从 ``MODULES`` 派生**（顺序/文案/图标与入口页同源）。 |
| `build_help_menu(bar: QMenuBar, window) -> QMenu` | 「帮助」：帮助文档 / 检查更新 / 关于。 |

#### `build_edit_menu(bar: QMenuBar, window) -> QMenu`

「编辑」：删除选中 / 插入图片 / 下载图片 / 打印图片（用户 2026-11-01）。

菜单层**不做业务判断**：是否可点、做什么全交给当前页（鸭子类型调
``can_edit_<能力>`` / ``edit_<能力>``，命名见 :data:`EDIT_MENU_ITEMS`）。
页面没实现某项能力 ⇒ 该项置灰（不认识当前页时四项全灰）。这样菜单不必
import 具体页面，PDF排版、图片拼版、去底色、检测、提取各自按能力接。

⚠️ 启用状态在 ``aboutToShow`` 现问：选中项/当前步是用户随时变的，缓存会过期。

#### `build_modules_menu(bar: QMenuBar, window) -> QMenu`

「独立功能」：**从 ``MODULES`` 派生**（顺序/文案/图标与入口页同源）。

⚠️ 这里**不**再写一份清单：左侧导航的「独立功能」入口页遍历的是同一个
``MODULES``（``desktop/modules/__init__.py`` 由 ``NAV_STEPS`` 派生），所以
"入口页里有的菜单里都有"，改模块只改 ``steps/spec.py`` 一处。

#### `build_help_menu(bar: QMenuBar, window) -> QMenu`

「帮助」：帮助文档 / 检查更新 / 关于。

返回的菜单上挂着 ``controller``（更新控制器）——``install_menu_bar`` 从它取
出来放到 ``window.update_controller``，这样"检查更新"只有**一个**实例
（忙标记、菜单项文案都在它身上，两个实例会各转各的）。

---

## `desktop.ui.menu.titlebar`

源码：[`desktop/ui/menu/titlebar.py`](../../desktop/ui/menu/titlebar.py)

无边框主窗口的自绘标题栏与菜单栏装配（自 ``desktop/ui/menu.py`` 拆出）。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `install_title_bar(window)` | 给**无边框主窗口**装自绘标题栏（图标 / 标题 / 菜单同排），返回标题栏。 |
| `install_menu_bar(window) -> QMenuBar` | 把菜单栏（文件 / 编辑 / 独立功能 / 帮助）插进**标题栏的标题之后**。 |

#### `install_title_bar(window)`

给**无边框主窗口**装自绘标题栏（图标 / 标题 / 菜单同排），返回标题栏。

⚠️⚠️ 为什么必须换成无边框自绘标题栏（用户 2026-10-15：「这个菜单**不要另起
一行**，要在上面**标题后面**」）：Windows 的原生标题栏由系统绘制，**任何 Qt
控件都塞不进去**；而 ``QMainWindow`` 自己的菜单栏天生是标题栏**下面的一整行**。
能做到"菜单和标题同排"的唯一路子是：窗口改无边框（``qframelesswindow`` 的
``FramelessMainWindow``）+ 自绘标题栏（qfluentwidgets 的 ``MSFluentTitleBar``，
自带最小化/最大化/关闭与拖拽）。拖拽、四边缩放、双击最大化、贴边吸附仍由
**系统原生**命中测试完成（``qframelesswindow`` 处理 ``WM_NCHITTEST`` 与
``SC_MOVE``），不是我们手写的近似实现。

三步接线（顺序有讲究）：

1. ``setTitleBar``：库钩子，换掉默认标题栏并挂到窗口上（它会 ``raise_()``）；
2. ``setMenuWidget``：把标题栏放进 ``QMainWindow`` 的**菜单位** ⇒ 它就是窗口
   最上面的一整行，且中央控件会自动让开（实测中央控件 y = 标题栏高），
   不用手工留白；
3. ``install_menu_bar``：把菜单栏插进标题栏布局的**标题之后**。

⚠️ 最后还要手工同步一次标题/图标：``FluentTitleBar`` 是靠
``windowTitleChanged / windowIconChanged`` 自动跟随的，而主窗口的
``setWindowTitle`` / ``setWindowIcon`` 都在本函数**之前**已经调过——那两个
信号已经错过了，不同步的话标题栏一片空白（实测）。

#### `install_menu_bar(window) -> QMenuBar`

把菜单栏（文件 / 编辑 / 独立功能 / 帮助）插进**标题栏的标题之后**。

⚠️ 用 ``QMenuBar(window.titleBar)`` 而**不是** ``window.menuBar()``：
``QMainWindow.menuBar()`` 会就地造出**标题栏下面的一整行**空菜单栏——那正是
用户不要的"另起一行"（而且它一旦被创建就永远占着那一行的位置）。

插入位置**现算**（``hBoxLayout.indexOf(titleLabel) + 1``）而不是写死索引：
标题栏布局里还有图标、间距与右侧按钮列，写死数字会在库更新布局时静默错位。

返回 ``QMenuBar`` 本身；一并留下三样引用：

- ``window.menu_bar``：自测与外部取菜单栏（**不要再调** ``window.menuBar()``）；
- ``window.menus``：三个顶级菜单（按文案取），**必须持有**——见下；
- ``window.update_controller``：更新控制器（自测与将来"启动时检查"共用同一个）。

⚠️⚠️ **三个菜单必须留下活引用，且必须显式指定父对象**（2026-10-15 实测踩到）：
PySide6 把 ``QMenuBar.addMenu("文案")`` 造出来的 ``QMenu`` **交给 Python 持有**
——返回的包装对象一旦被回收，C++ 侧的菜单就跟着销毁，而菜单栏上的 action 仍
指着一个悬空菜单：表现是**菜单条还在、点开却没有内容**，且读它的地方直接抛
``RuntimeError: Internal C++ object (QMenu) already deleted``（连读都读不到）。
所以这里一律 ``QMenu(文案, bar)`` 显式给父 + 用 ``window.menus`` 留引用，
两道保险都在。别退回 ``bar.addMenu("文案")`` 那种一行写法。

---

## `desktop.ui.menu.updates`

源码：[`desktop/ui/menu/updates.py`](../../desktop/ui/menu/updates.py)

「检查更新」控制器（自 ``desktop/ui/menu.py`` 拆出）。

### `class UpdateController(QObject)`

「检查更新」的编排者：一次一个请求，结果用弹窗汇报。

三条硬约束：

1. **重入防护**：连点菜单不叠出第二个请求（``_checking``），期间菜单项
   **置灰**并改名「正在检查更新…」，用户看得见"正在跑"；
2. **网络在子线程**（``window.run_worker``，见 ``WorkerHost``）；
3. **收尾幂等**：``_finish`` 由 worker 信号与线程结束两条路都会调到，
   重复调用只生效一次。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(window, action: QAction, parent=None)` | — |
| `check() -> None` | 查一次 GitHub Release 最新版：**先弹「正在检查」窗，再弹结果窗**。 |
| `check_silently(auto: bool=False) -> None` | **后台静默**检查一次（启动时自动跑，用户 2026-10-15）。 |

##### `check() -> None`

查一次 GitHub Release 最新版：**先弹「正在检查」窗，再弹结果窗**。

用户 2026-10-15：「检查更新，先出弹窗，再反馈结果」——点下去立刻要有可见反馈
（后台要并发测四条线路，可能几秒），不能像以前那样只有菜单项变灰 + 静默等。

⚠️ 若此刻正有一次**静默**检查在飞（启动时自动跑的那次），这里**升级**成显式
检查（挂上检查窗、结果照常弹），而不是回一句"正在检查"——用户在启动几秒内
就点菜单是完全正常的事，让他白等一次很没道理；同一次请求两种模式共用。

##### `check_silently(auto: bool=False) -> None`

**后台静默**检查一次（启动时自动跑，用户 2026-10-15）。

与显式检查的三点不同：

1. **不弹任何窗**（没有「正在检查」窗，也没有结果窗）——启动时不该打扰用户；
2. **不动菜单项文案**（不置灰、不写"正在检查更新…"）——避免启动瞬间闪一下；
3. 只有**发现有新版本**时，才在菜单项上挂提示（:data:`NEW_VERSION_SUFFIX`，
   版本号进 tooltip），失败则完全安静（网络不好时别在启动日志里刷错误）。

``auto``（用户 2026-11-02）：发现新版本后**自动下载安装包**，不弹进度窗；
由启动接线按设置页的「自动更新软件」传入（默认 ``False``，显式调用/自测
走的仍是"只提示、不自动下"的老口径）。

---

## `desktop.ui.menu.verdicts`

源码：[`desktop/ui/menu/verdicts.py`](../../desktop/ui/menu/verdicts.py)

检查更新的纯数据结论（自 ``desktop/ui/menu.py`` 拆出，不碰控件）。

### `class UpdateVerdict`

一次检查更新该呈现什么（纯数据，自测直接断言它，不碰控件）。

- ``ok_text`` 决定**主按钮**的语义：:data:`BUTTON_DOWNLOAD` = 应用内下载、
  :data:`BUTTON_INSTALL` = 立即重启安装、:data:`BUTTON_RETRY` = 换线路重试；
  其余（``BUTTON_OK``）只关窗。
- ``link`` 非空 ⇒ 正文里附一行**可复制的下载地址**；
- ``browser_url`` 非空 ⇒ 次按钮「前往下载页」开浏览器（**备用**，用户自己下）。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `update_result(kind: str, *, current: str, latest: dict \| None=None, target: UpdateTarget \| None=None, can_download: bool=True) -> UpdateVerdict` | 把一次检查结果收成 :class:`UpdateVerdict`。 |
| `data_package_result(kind: str, *, current: int, latest: dict \| None=None) -> UpdateVerdict` | 把一次「去底色数据包检查」结果收成 :class:`UpdateVerdict`（纯数据）。 |
| `about_rows(window=None) -> list[tuple[str, str]]` | 「关于」弹窗的行（``(键, 值)``）。纯数据，自测直接断言。 |

#### `update_result(kind: str, *, current: str, latest: dict | None=None, target: UpdateTarget | None=None, can_download: bool=True) -> UpdateVerdict`

把一次检查结果收成 :class:`UpdateVerdict`。

``kind`` 取 ``RESULT_LATEST`` / ``RESULT_NEWER`` / 失败分类串
（``network`` / ``not_found`` / ``rate_limited`` / ``bad_json`` / ``http:<code>``）。

``target``（用户 2026-12-01）：这次检查给**哪种形态**准备的包——正文照它说明
「本次更新是 Windows 安装版 / Linux 绿色版 …」，收尾说法也随之不同（安装向导
vs 解压覆盖 vs ``apt install``）。缺省＝本机当前形态。

``can_download``：release 里**有没有**匹配本机形态的资产。没有时主按钮降级成
:data:`BUTTON_BROWSER`（去下载页自己挑）——总比给一个"点了没反应"的「下载」好。

⚠️ 正文**不用 markdown 粗体**（``**…**``）：内容面板是普通 QLabel，星号会
原样显示出来（与 ``_ask_overwrite`` 同款教训）。

线路（用户 2026-10-15：「github 容易被 ban，所以可以使用代理……检测更新，下载
更新的时候，可以选择测试选择最优方案」）：worker 已经把**四条线路（直连 + 三个
gh-proxy 镜像）都测过速**，``latest`` 里带着 ``mirror_label`` / ``download_url`` /
``ranking``——这里把它们写进正文：用户看得见这次走的是哪条、多快，下载地址也是
**拼过该线路前缀**的那个（不然给了地址还是被 ban）。

#### `data_package_result(kind: str, *, current: int, latest: dict | None=None) -> UpdateVerdict`

把一次「去底色数据包检查」结果收成 :class:`UpdateVerdict`（纯数据）。

``kind`` 取 ``RESULT_LATEST`` / ``RESULT_NEWER`` / 失败分类串。与
:func:`update_result` 的关键区别：**没有外链备用按钮**——有新版时主按钮是
:data:`BUTTON_DOWNLOAD`（「下载」），点了由控制器**在程序内**下载并替换，
而不是开浏览器（用户 2026-10-16：「不要让用户自己去下载」）。

``current`` 是**本机已安装版本**（整数）；``latest`` 是检查结果
（``data_package_worker.fetch_data_json`` 的返回，含 ``info`` 与线路信息）。

#### `about_rows(window=None) -> list[tuple[str, str]]`

「关于」弹窗的行（``(键, 值)``）。纯数据，自测直接断言。

版本取 ``config.VERSION``（**唯一来源**）；程序名取窗口标题（不 import
``desktop.app``——那会与本模块形成循环导入）；数据目录取 ``window.store.root``
（没有 store 时省略该行）。

---

## `desktop.ui.modal_quiet`

源码：[`desktop/ui/modal_quiet.py`](../../desktop/ui/modal_quiet.py)

模态弹窗期间的「宿主窗口点击静音」。

Qt 对**被模态阻塞的窗口**上的鼠标按下会 ``QApplication::beep()``——Windows
上就是一声"当"。实机表现（2026-11-15 用户报）：拼版页勾选多页后点
「批量删除」，确认框弹出的那一瞬间再点一下（连点、或习惯性的第二下确认），
那一下就落在弹窗**外面**的宿主窗口上：功能没坏，但"当当"响。

本模块按 **HWND** 精确判断一条鼠标消息落在谁身上：
``GetAncestor(hwnd, GA_ROOT)`` 命中「宿主顶层窗口」就吞掉这条消息——不响、
也不动作，与系统原生「禁用窗口」的行为一致。确认框自己是另一个顶层窗口，
不在名单里，点它照常生效。

⚠️ 只吞**按下/抬起/双击**，不动 ``WM_MOUSEMOVE``：移动照常，弹窗的悬停态
才不失灵。

⚠️ 非 Windows 平台（以及 offscreen 平台）根本不会有原生事件经过这里，
本模块等价于空操作，调用侧不必按平台分支。

用法（宿主窗口在整个弹窗生命周期内静音）::

    self._mute = HostClickMute(parent)
    # 弹窗 show 时
    self._mute.start()
    # 弹窗 hide / 关闭时（幂等，可重复调用）
    self._mute.stop()

### 模块常量

| 名称 | 值 |
| --- | --- |
| _GA_ROOT | `2` |

### `class HostClickMute`

让 ``host`` 这棵窗口在弹窗期间「点了不出声」。

``host`` 传哪个 widget 都行——内部取它的**顶层窗口**（真窗口）hwnd；
宿主还没上屏（``winId()`` 拿不到）时 :meth:`start` 直接跳过，不报错。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(host: QWidget \| None)` | — |
| `start() -> None` | 开始静音（幂等；非 Windows / 无宿主时什么都不做）。 |
| `stop() -> None` | 结束静音（幂等，可重复调用）。 |

---

## `desktop.ui.native_minimize`

源码：[`desktop/ui/native_minimize.py`](../../desktop/ui/native_minimize.py)

给无边框窗口补回原生「最小化/最大化」样式位，修两个 Windows 老毛病：

**现象**（2026-11-18 用户报障）：

1. 主窗口点「最小化」后，屏幕**左下角**（任务栏正上方）残留一小块窗口
   ——那是整个窗口被 Windows 缩成的"老式最小化瓦片"，自绘标题栏那一截
   被原样画在里面；
2. 最小化后**任务栏上没有这个窗口的按钮**，用户没法从任务栏把它还原。

**根因**：主窗口基类是 ``qframelesswindow.FramelessMainWindow``（Qt 的
``FramelessWindowHint``），Win32 层是 ``WS_POPUP`` 窗口，**没有
``WS_MINIMIZEBOX`` 样式位**。Windows 对没有 ``WS_MINIMIZEBOX`` 的窗口执行
最小化时不走"最小化动画 + 收进任务栏"那套现代流程，而是退回 Win 3.x 时代
的图标瓦片行为：把窗口缩小成一小块画在屏幕左下角。任务栏自然也就没有按钮
可点。``qframelesswindow`` 0.8.2 没有补回这个样式位（它的标题栏
``minBtn`` 直接调 ``showMinimized()``，原生层没有任何补偿）。

**修复**：窗口构造后用 ``SetWindowLongPtrW`` 给原生样式补上
``WS_MINIMIZEBOX | WS_MAXIMIZEBOX | WS_SYSMENU``（MSDN 要求 MINIMIZEBOX
必须与 SYSMENU 同给），再 ``SetWindowPos(SWP_FRAMECHANGED)`` 让样式生效。
副作用全是正面的：最小化动画恢复、任务栏按钮正常、Win11 悬停最大化按钮的
Snap Layout 也能弹出来。

⚠️ 只在**真有原生 HWND** 时动手：离屏自测（``QT_QPA_PLATFORM=offscreen``）
拿到的 winId 不是真窗口句柄，``GetWindowLong`` 会失败——函数原样返回
``False``，绝不抛异常，调用点无脑一行即可。

### 模块常量

| 名称 | 值 |
| --- | --- |
| WS_SYSMENU | `524288` |
| WS_MINIMIZEBOX | `131072` |
| WS_MAXIMIZEBOX | `65536` |
| WS_EX_APPWINDOW | `262144` |
| SWP_NOSIZE | `1` |
| SWP_NOMOVE | `2` |
| SWP_NOZORDER | `4` |
| SWP_FRAMECHANGED | `32` |
| TASKBAR_BUTTON_ENV | `"GUJI_NO_TASKBAR_BUTTON"` |

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `enable_native_minimize(window) -> bool` | 给 ``window`` 的原生窗口补回最小化/最大化样式位。 |
| `enable_taskbar_button(window) -> bool` | 给**子窗口**（被主窗口拥有的对话框）补 ``WS_EX_APPWINDOW``。 |

#### `enable_native_minimize(window) -> bool`

给 ``window`` 的原生窗口补回最小化/最大化样式位。

返回 ``True`` = 样式已具备（本来就够位或这次改成功）；
返回 ``False`` = 环境（非 Windows / 离屏无真句柄 / API 失败）不允许改，
调用方不需要也不能拿它做分支——宁可维持旧行为，也不抛异常打断启动。

#### `enable_taskbar_button(window) -> bool`

给**子窗口**（被主窗口拥有的对话框）补 ``WS_EX_APPWINDOW``。

背景（2026-11-18 用户报障）：图片预览/编辑这类弹窗在 Win32 层是
**owned window**——Windows 默认不给被拥有的窗口任务栏按钮，于是它们
在任务栏上是隐形的：悬停主程序图标看不到它们，最小化后也没有按钮可点。
补上 ``WS_EX_APPWINDOW`` 后强制获得自己的任务栏按钮（Alt+Tab 同步可见），
且父子关系原样保留——居中、置顶、模态行为都不变。

⚠️ 必须在该窗口**最后一次 ``setWindowFlags`` 之后**调用：那会重建原生
窗口，先打的样式位会丢。返回值语义与 :func:`enable_native_minimize` 一致。

---

## `desktop.ui.qt_log`

源码：[`desktop/ui/qt_log.py`](../../desktop/ui/qt_log.py)

把 Qt 自己的消息（warning/fatal/debug）接进崩溃日志。

为什么要它：Qt 崩溃前几乎总会先骂几句——``QPainter::begin: Paint device
returned engine == 0``、``QWidget::paintEngine: Should no longer be called``、
``QBackingStore::endPaint() called with active painter`` 之类。GUI 是 windowed
程序没有控制台，这些话平时全被丢掉；接进 ``crash.log`` 之后，崩之前的上下文
就能和栈一起看（2026-11-21 排查 ``QScreen::geometry`` 崩溃时加的）。

⚠️ 处理器里**只写文件**，不做任何可能重入 Qt 的事；写不进去就静默丢弃。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `install() -> None` | 装上处理器（幂等：Qt 侧本来就只留一个）。 |

---

## `desktop.ui.qt_platform`

源码：[`desktop/ui/qt_platform.py`](../../desktop/ui/qt_platform.py)

Linux 上选哪个 Qt 平台插件：**默认走 XWayland（xcb）**。

为什么（2026-12-01，用户实测定性）
--------------------------------
原生 Wayland 下，一扇**盖住宿主窗口的临时窗**（我们的图片预览弹窗）关掉之后，
GNOME 把主窗的 surface 留在"未暴露"，Qt 就不再往合成器提交新帧：

* 界面停在最后一帧 —— 用户看到的是"页面卡顿、点了没反应"；
* 输入和逻辑却完全正常 —— 点击照收、状态照变、**点图片还能再弹一次**；
* Python 栈上什么都看不到 —— 没有卡顿看门狗、没有抓取、没有模态窗，日志空白。

同一份代码用 ``QT_QPA_PLATFORM=xcb``（XWayland）跑**完全正常**（用户实测）。
这条链路（Qt 6.10 + Mutter）我们改不动，就在入口选一条能用的路：**默认 xcb**。

规则（只夹不猜，任何一条不满足就原样不动）
------------------------------------------
1. 只对 Linux 生效；
2. 用户/环境**已经指定** ``QT_QPA_PLATFORM`` 就听他的；
3. 想临时换回去：``GUJI_QPA_PLATFORM=wayland``（或 xcb/offscreen 任意值）——
   这个变量优先级最高，写进新进程的 ``QT_QPA_PLATFORM``；
4. 只有"确实是 Wayland 会话 + 有 ``DISPLAY``（XWayland 可用）+ xcb 插件在位"
   才切；纯 Wayland（没有 XWayland）时保持原样，绝不把程序搞成起不来。

⚠️ 必须在**创建 QApplication 之前**调（见 ``desktop/app.py::main`` 开头）：平台
插件是 QApplication 构造时选的，之后改环境变量没用。

### 模块常量

| 名称 | 值 |
| --- | --- |
| FORCE_ENV | `"GUJI_QPA_PLATFORM"` |
| DPI_AWARENESS_ENV | `"GUJI_DPI_AWARENESS"` |
| WINDOWS_DEFAULT | `"windows:dpiawareness=1"` |

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `pick_linux_platform(env: Mapping[str, str], *, has_xcb: bool, platform: str='') -> str \| None` | 算出该往 ``QT_QPA_PLATFORM`` 写什么；返回 ``None`` 表示**不动**。 |
| `xcb_plugin_available() -> bool` | 这个 Qt 构建里有没有 xcb 平台插件（只看文件在不在）。 |
| `pick_windows_dpi_awareness(env: Mapping[str, str], platform: str='') -> str \| None` | Windows 要不要把 ``QT_QPA_PLATFORM`` 定成 ``windows:dpiawareness=1``。 |
| `prefer_windows_dpi() -> str \| None` | 按 :func:`pick_windows_dpi_awareness` 的结论改环境变量，返回设上的值。 |
| `prefer_xwayland() -> str \| None` | 按 :func:`pick_linux_platform` 的结论改环境变量，返回设上的平台名。 |

#### `pick_linux_platform(env: Mapping[str, str], *, has_xcb: bool, platform: str='') -> str | None`

算出该往 ``QT_QPA_PLATFORM`` 写什么；返回 ``None`` 表示**不动**。

纯函数：所有外部事实（环境变量、插件是否存在、系统）都由参数喂进来，
便于直接断言边界（见 ``tests/selftests/ui/qt_platform.py``）。

#### `pick_windows_dpi_awareness(env: Mapping[str, str], platform: str='') -> str | None`

Windows 要不要把 ``QT_QPA_PLATFORM`` 定成 ``windows:dpiawareness=1``。

为什么（2026-12-17，用户实测定性）：本机 2560×1440 @ **125%**，Qt 6.10 在
**Per-Monitor V2** 感知下自翻车——没有任何系统显示事件，进程内把窗口挂到
DPR=1.0 的屏上：整窗与文字一起 ×0.8 变小（1/1.25）、页面碎片，expose 时刷
``cached device pixel ratio stale``，极端时序下还撞
``Cannot create window: no screens available`` qFatal。降成**系统 DPI
感知**后，Windows 对进程恒报系统 DPI（125% 下 DPR 恒 1.25），单屏渲染
结果不变（原生分辨率、不虚化），这一族 DPR bug 全部失去触发条件。代价：
多屏且不同缩放时非主屏是位图拉伸（发虚）——可接受，且可用
``GUJI_DPI_AWARENESS=permonitorv2`` 改回。

规则（与 :func:`pick_linux_platform` 同一「只夹不猜」口径）：

1. 只对 Windows 生效；
2. ``GUJI_DPI_AWARENESS`` 显式给了值（如 ``permonitorv2``）就照办，
   给了空串就**不动**；
3. ``QT_QPA_PLATFORM`` 已被指定（offscreen/minimal/自定义）就不抢——
   往 offscreen 上拼 dpiawareness 会直接起不来；
4. 返回 ``None`` = 不动环境变量。

#### `prefer_windows_dpi() -> str | None`

按 :func:`pick_windows_dpi_awareness` 的结论改环境变量，返回设上的值。

⚠️ 与 :func:`prefer_xwayland` 一样：必须在 QApplication 之前调用。

#### `prefer_xwayland() -> str | None`

按 :func:`pick_linux_platform` 的结论改环境变量，返回设上的平台名。

幂等：重复调用只会重复设同一个值，不会来回改。

---

## `desktop.ui.screen_watch`

源码：[`desktop/ui/screen_watch.py`](../../desktop/ui/screen_watch.py)

屏幕生命周期取证 + 空屏瞬间的窗口藏匿（2026-12-17）。

背景（当天 06:44 生产崩溃）：用户在改显示器分辨率的同时操作拼版，06:44:28
主窗口 expose 时 Qt 连报三条 ``cached device pixel ratio value was stale``
（＝显示重配置已发生），06:44:43 创建某个新原生窗口时 Qt 的屏幕清单为空，
直接 ``qFatal``：``Cannot create window: no screens available``，进程当场死。

Qt 对显示器重配置（改分辨率/缩放、拔插屏、RDP 断连）的处理是「先删屏再加
屏」：删到 0 块的瞬间再去创建原生窗口（对话框/菜单/tooltip 都算）就会撞上
这条致命错误。这不是应用代码的 bug，但应用可以**避开**：

1. **取证**：把 ``screenAdded`` / ``screenRemoved`` / ``primaryScreenChanged``
   与每块屏的 ``geometryChanged``（＝分辨率真变了）、
   ``logicalDotsPerInchChanged``（＝缩放变了）接进 crash.log 面包屑。下次再
   崩，一翻日志就知道屏幕什么时候少、什么时候回来、致命错误落在哪个空档。
2. **藏匿**：屏幕删到 0 块时把所有可见顶层窗口 ``hide()``（记下清单），屏幕
   回来时再 ``show()`` 原样恢复。界面藏了用户就点不到 ⇒ 不会新开对话框，
   qFatal 最主要的入口就没了；Qt 内部自建的窗口（tooltip 之类）管不到，但
   界面不可见时它们同样没有触发机会。正常改分辨率（屏幕不归零）完全不触发
   藏匿，用户无感。
3. **收敛刷新**：屏幕事件停 400ms 后把可见顶层窗口 ``hide + show`` 重新
   上屏一次，并对 ``QMainWindow`` 重补 ``WS_MINIMIZEBOX`` 样式位——对付
   stale DPR 的「窗口变小/文字变小/多出不搭小窗口」（2026-12-17 用户实拍）：
   Qt 重建 ``WS_POPUP`` 主窗的原生窗口后，旧 expose 用的还是缓存 DPR，且
   ``enable_native_minimize`` 打的样式位随原生窗口重建而丢。

⚠️ 纯观测 + 显隐，不碰任何业务状态；装不上/信号异常都只打一行，绝不拦启动
（与 ``qt_log`` / ``input_watch`` 同一口径）。

### 模块常量

| 名称 | 值 |
| --- | --- |
| _REFRESH_DEBOUNCE_MS | `400` |

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `install(app) -> None` | 装上屏幕生命周期守卫（幂等；失败静默，绝不抛）。 |
| `hidden_count() -> int` | 当前被藏匿的顶层窗口数（自测/排查用）。 |

---

## `desktop.ui.segmented_toggle`

源码：[`desktop/ui/segmented_toggle.py`](../../desktop/ui/segmented_toggle.py)

分段开关控件：一行内互斥选择几个视图形态。

从 `desktop/ui/widgets.py` 拆出（见 docs/dev/refactor-modularity.md §3.B）——
它独占 170 行，且只被「去底色结果 / 原图」这类视图切换用到，与 widgets 里
其余通用控件不是一回事。

原 widgets.py 仍 re-export 本类，调用点无需改动。

### `class SegmentedToggle(QWidget)`

分段开关：一行内互斥选择几个视图形态。

用于「去底色结果 / 原图」这类同一视图的形态切换。自绘而非用
qfluentwidgets 的 ``SegmentedWidget``——后者是给页面导航设计的
（底部指示条、无法单独禁用某一项），而这里需要「还没有去底色结果时
禁用其中一项」的语义。

**选中态要一眼看得出**，所以三处一起给对比度（只靠白底滑块是不够的，
浅底卡片上白滑块几乎看不出来）：

- 轨道用 ``SURFACE_SUNKEN``（比 ``SURFACE_SOFT`` 明显重一档的灰底），
  白滑块压在上面才有边界；
- 选中项文字用主色 ``ACCENT`` 且加粗，未选中项用 ``INK_SOFT``；
- 禁用项转 ``INK_DISABLED``，比「未选中但可用」再淡一档，不会混淆。

只有用户点击才发 ``current_changed``；``set_current`` 是程序化切换，
不发信号（否则回流切换会自我递归）。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(items: Sequence[Sequence[str]], parent=None)` | items 为 ``[(键, 文案), ...]``，默认选中第一项。 |
| `current() -> str` | 当前选中项的键。 |
| `keys() -> list[str]` | 全部段的键，顺序即摆放顺序（自测核"有几段、都是谁"用）。 |
| `set_current(key: str) -> None` | 程序化切换选中项，不发 ``current_changed``。 |
| `set_item_enabled(key: str, enabled: bool) -> None` | 启用/禁用某一项；禁用项不可悬停、不可点击，文案变灰。 |
| `is_item_enabled(key: str) -> bool` | 某一项当前是否可用。 |
| `sizeHint() -> QSize` | Qt 覆写：建议尺寸。 |
| `minimumSizeHint() -> QSize` | Qt 覆写：最小建议尺寸。 |
| `mouseMoveEvent(event) -> None` | Qt 事件覆写：移动（拖拽 / 缩放中的实时更新）。 |
| `leaveEvent(event) -> None` | Qt 事件覆写：鼠标移出时恢复常态。 |
| `mousePressEvent(event) -> None` | Qt 事件覆写：按下（选中 / 开始拖拽或绘制）。 |
| `mouseDoubleClickEvent(event) -> None` | 双击＝"快速点两下"的第二下：Qt 不把它当 press 派发，这里补上。 |
| `resizeEvent(event) -> None` | Qt 事件覆写：尺寸变化时重算布局 / 重新缩放。 |
| `changeEvent(event) -> None` | 字体变了段宽就变了 ⇒ 命中层跟着重铺。 |
| `paintEvent(event) -> None` | Qt 事件覆写：自绘控件外观（本项目控件不走样式表）。 |

---

## `desktop.ui.style`

源码：[`desktop/ui/style.py`](../../desktop/ui/style.py)

应用级外观设置：字体、主题色、全局样式表。

只覆盖三类东西，其余交给 qfluentwidgets 自己的绘制，避免和它的
代理/动画打架：

1. 全局字体（中文优先，Windows/Linux 都有回退）；
2. 窗口底色与滚动条：默认的浅灰偏冷、滚动条过粗；
3. 少数原生控件（表格）的描边与圆角。

注意：日志文本域（`#logView`）的样式**不在**这里——qfluentwidgets 的
`TextEdit` 构造时会给控件自身设样式表，控件级优先级高于应用级，写在全局
QSS 里不会生效；它由 `desktop.components.log_panel.apply_log_view_style`
在控件上设置。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `resolve_font_family() -> str` | 挑一个系统里存在的中文字体族，避免落到无衬线默认字体。 |
| `apply_app_style(app) -> None` | 统一字体/主题色/全局样式（在创建主窗口前调用）。 |
| `global_stylesheet() -> str` | 生成应用全局样式表（底色 / 滚动条 / 表格边框）。 |

#### `global_stylesheet() -> str`

生成应用全局样式表（底色 / 滚动条 / 表格边框）。

只给窗口与 #pageRoot 上色，避免把嵌套的 QStackedWidget 刷灰；其余外观
交给 qfluentwidgets 自绘，不与它的代理/动画打架。字体族不在这里设，
由 ``apply_app_style`` 通过 ``app.setFont`` 统一指定。

---

## `desktop.ui.surface_resume`

源码：[`desktop/ui/surface_resume.py`](../../desktop/ui/surface_resume.py)

把宿主窗口的 Wayland surface 从"挂起"里救回来。

**病**（2026-12-01 用户：「只要图片弹窗了，页面就不再反映；点图片还能二次弹窗，
只是页面不再变化」）
--------------------------------------------------------------------------
GNOME/Wayland 下，一扇**盖住宿主窗口的临时窗（图片预览弹窗）**被映射后，合成器
会把宿主窗口的 surface 置为「未暴露」（``QWindow.isExposed() == False``）；
**弹窗关掉后它不会自动恢复**。Qt 在未暴露的窗口上不再把新帧提交给合成器，于是：

* 界面停在最后一帧 —— 用户看到的是"页面卡顿、点了没反应"；
* 但输入与逻辑完全正常 —— 点击照收、状态照变、**点图片还能再弹一次**；
* Python 栈上什么都看不到 —— 没有卡顿看门狗、没有抓取、没有模态窗，日志一片空白。

实测（本机 GNOME/Wayland，Qt 6.10.3，全屏宿主窗口以排除"被别的窗口遮挡"的干扰）::

    全屏进场             exposed=True   paints=690
    静置 1s              exposed=True   paints=0
    弹窗开着             exposed=False          ← 一开就挂起
    关窗后 250~1000ms    exposed=False  paints=0   ← 自己永远回不来
    QWindow.setVisible(False)→(True)  exposed=True  paints=417  ← 只有这条路有效
    接上本模块后：
    关窗后 0.6~1.6s      exposed=True   paints=129（切步骤真的重绘了）

``requestUpdate()`` / ``raise_()`` / ``activateWindow()`` / ``requestActivate()`` /
``resize()`` **全都没用**（都实测过）；唯一有效的是让原生窗口**重新映射一次**。

为什么不直接 ``QWidget.hide()/show()``：那会走控件层、触发 ``hideEvent`` ——
详情页的 ``hideEvent`` 会**释放预览位图**、停掉实时预览，等于把页面状态也搞坏。
这里只动原生窗口（``QWindow.setVisible``），控件树一个标记都不改。

⚠️ 三条触发（见 :class:`SurfaceWatch`），**都只在"确实冻住"时才动手**：

1. **关窗即时**：任何顶层窗隐藏后 120ms 查一次；
2. **切回即修**：宿主收到 ``WindowActivate`` 时查一次（与上次修复隔开 1s——
   否则 unmap/map 自己触发的激活会形成死循环，实测打出 5000+ 次重绘）；
3. **常驻巡检**：每 2s 一次，6s 冷却。

动手的**三个条件必须同时成立**：本程序在前台、宿主可见且没最小化、
``isExposed()`` 为假。少一条都不动——修复动作是一次 unmap/map，代价是整窗
重绘（实测 500~2400 次 paint），用户能看见"闪一下"。

⚠️ 2026-12-01 教训：曾为了"必现"加过一条"Wayland 上关窗就无条件叫醒"，结果
用户反馈**所有窗口开/关都闪一下**——拿"保险"换掉的手感，比偶尔漏修更糟。
现在宁可漏修（日志里有 ``[surface]`` 留痕），也不碰正常的窗口。

### 模块常量

| 名称 | 值 |
| --- | --- |
| CHECK_MS | `200` |
| WATCH_MS | `1600` |
| MAX_MAPS | `3` |
| WATCH_INTERVAL_MS | `2000` |
| WATCH_COOLDOWN_MS | `6000` |
| AFTER_HIDE_DELAY_MS | `120` |
| ACTIVATE_SUPPRESS_S | `1.0` |

### `class SurfaceWatch(QObject)`

常驻巡检 + 顶层窗关闭后的即时修复。

为什么要两层（2026-12-01）：

* **即时层**：任何顶层窗（图片预览、编辑器、打印、文件框……）隐藏后
  ``AFTER_HIDE_DELAY_MS`` 查一次宿主 —— 这就是用户看到的"关掉弹窗那一
  瞬间页面就活了"。挂在**应用级事件过滤器**上，而不是逐个弹窗里挂钩子：
  以后新加的弹窗不用再记得这件事。
* **巡检层**：每 ``WATCH_INTERVAL_MS`` 兜一次底（合成器慢一拍、恢复后又
  被挂起这两种实测形态都出现过）。带冷却，窗口真被别的程序盖住时不会
  反复折腾。

开销：关窗时一次 ``isExposed()``；其余时间每 2s 一次，正常情况**永远不触发
修复**。修复动作有冷却与次数上限（见 :func:`resume_if_unexposed`）。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(window, interval_ms: int=WATCH_INTERVAL_MS, cooldown_ms: int=WATCH_COOLDOWN_MS, on_log=None) -> None` | :param window: 宿主顶层窗口（一般是主窗口）。 |
| `start() -> 'SurfaceWatch'` | 启动巡检；同时挂上应用级事件过滤器（顶层窗隐藏即修）。 |
| `stop() -> None` | — |
| `eventFilter(obj, event) -> bool` | Qt 事件过滤器。 |

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `host_frozen(window) -> bool` | 宿主窗口是不是"看得见但画面停住了"（判据只在这一处）。 |
| `host_needs_revive(window) -> bool` | 画面**是不是不更新了**（命中任一条就算，见 :func:`window_state`）。 |
| `resume_if_unexposed(window, *, reason: str='', on_log=None, watch_ms: int=WATCH_MS) -> bool` | 宿主 surface 若被挂起就叫醒它，并在 ``watch_ms`` 内巡检，返回是否动过手。 |
| `window_state(window) -> str` | 一行状态摘要：排查"画面不更新"到底卡在哪一层。 |
| `revive_window(window, *, reason: str='手动重绘', on_log=None) -> bool` | **把"画面不更新"的所有已知开关一次复位**，并把前后状态写进日志。 |

#### `host_frozen(window) -> bool`

宿主窗口是不是"看得见但画面停住了"（判据只在这一处）。

三个条件全成立才算：

* 拿得到窗口句柄（还没析构）；
* ``isExposed()`` 为假 —— 合成器认为这块 surface 不用画；
* 宿主**确实该在屏幕上**（``isVisible()`` 且没最小化）。用户切到别的程序
  或自己最小化了窗口时，未暴露是**正常状态**，那时去重新映射只会把焦点
  抢回来，反而是骚扰。

#### `host_needs_revive(window) -> bool`

画面**是不是不更新了**（命中任一条就算，见 :func:`window_state`）。

比只看 ``QWindow.isExposed()`` 宽一层（2026-12-01 用户："重映射也不对"）：
如果卡在**控件层**（``updatesEnabled=False``），重映射窗口毫无用处——Qt
压根不往控件树发 paint 事件。那是明确异常，命中即修，且修它**不需要**
unmap/map（不会闪）。

⚠️ Qt 还有一层私有状态（``WA_WState_Exposed``，控件从没收到过 expose 就会
把 paint 全丢掉），但 PySide6 没暴露这个枚举，查不了也改不了——只能靠
``QWindow.isExposed()`` 间接推断。

#### `resume_if_unexposed(window, *, reason: str='', on_log=None, watch_ms: int=WATCH_MS) -> bool`

宿主 surface 若被挂起就叫醒它，并在 ``watch_ms`` 内巡检，返回是否动过手。

``reason`` 只用于日志（哪条关窗路径触发的）；``on_log`` 是写日志的回调
（一般是 ``crash_log.breadcrumb``），不传则静默——取证设施不许影响修复。

⚠️ 定时器 parent 挂在宿主窗口上：窗口一析构，巡检自动停，不会有野回调。

#### `window_state(window) -> str`

一行状态摘要：排查"画面不更新"到底卡在哪一层。

三个层次要分开看，缺一层就会误判：

* **控件层**：``isVisible`` / ``isEnabled`` / ``updatesEnabled`` —— 任一不对，
  Qt 连 ``paintEvent`` 都不会发（``WA_WState_Exposed`` 是 Qt 私有枚举，
  PySide6 没暴露，查不了；留个心眼即可）；
* **窗口层**：``QWindow.isExposed`` / ``isActive`` / ``type``；
* **应用层**：``applicationState``（切到别的程序时"未暴露"是正常的）。

#### `revive_window(window, *, reason: str='手动重绘', on_log=None) -> bool`

**把"画面不更新"的所有已知开关一次复位**，并把前后状态写进日志。

为什么不再只做"重新映射"（2026-12-01 用户："重映射也不对"）：unmap/map 只
修得了窗口层（``QWindow.isExposed``）；如果卡在**控件层**（
``updatesEnabled=False``），重映射没用，
Qt 照样不往控件树发 paint。这里按层次依次复位，并留下前后状态——下次现场
一眼就能看出是哪一层。

顺序有讲究：先修控件层（最便宜），再修窗口层（会闪）。

``Ctrl+Shift+R`` 就挂在这里（见 ``desktop/app.py``）。

---

## `desktop.ui.theme`

源码：[`desktop/ui/theme.py`](../../desktop/ui/theme.py)

界面设计令牌：颜色、间距、圆角、字号。

全应用只在这里定义视觉常量，页面/组件一律引用这里的名字，避免出现
"这里 #E5E9F0、那里 #EEF1F4" 的散落色值。换算关系（Fluent 基准）:

- 间距按 4 的倍数：XS=4 / SM=8 / MD=12 / LG=16 / XL=24
- 圆角三档：控件 6、卡片 10、大容器 14
- 文本三级：正文 INK、次要 INK_SOFT、辅助/占位 INK_FAINT

### 模块常量

| 名称 | 值 |
| --- | --- |
| INK | `"#1A1D21"` |
| INK_SOFT | `"#4E5862"` |
| INK_FAINT | `"#8B949D"` |
| INK_DISABLED | `"#B7BEC5"` |
| CANVAS | `"#F3F5F7"` |
| SURFACE | `"#FFFFFF"` |
| SURFACE_SOFT | `"#F7F9FB"` |
| SURFACE_HOVER | `"#EEF3F6"` |
| SURFACE_SUNKEN | `"#E4EAEF"` |
| BORDER | `"#E2E7EC"` |
| BORDER_SOFT | `"#EDF1F4"` |
| BORDER_STRONG | `"#C9D1D8"` |
| ACCENT | `"#0E7C8B"` |
| ACCENT_HOVER | `"#0B6A77"` |
| ACCENT_SOFT | `"#E6F2F4"` |
| SUCCESS | `"#0F7B3F"` |
| SUCCESS_SOFT | `"#E7F4EC"` |
| WARNING | `"#B9760A"` |
| WARNING_SOFT | `"#FBF2E2"` |
| DANGER | `"#C93A3A"` |
| DANGER_HOVER | `"#B03333"` |
| DANGER_PRESSED | `"#962B2B"` |
| DANGER_SOFT | `"#FBEAEA"` |
| NEUTRAL | `"#7A838C"` |
| NEUTRAL_SOFT | `"#EFF2F4"` |
| SPACE_XS | `4` |
| SPACE_SM | `8` |
| SPACE_MD | `12` |
| SPACE_LG | `16` |
| SPACE_XL | `24` |
| RADIUS_SM | `6` |
| RADIUS_MD | `10` |
| RADIUS_LG | `14` |
| SCROLLBAR_WIDTH | `10` |
| SCROLLBAR_MARGIN | `2` |
| SIZE_CAPTION | `12` |
| SIZE_BODY | `13` |
| SIZE_LABEL | `14` |
| SIZE_SUBTITLE | `16` |
| SIZE_TITLE | `22` |
| SIZE_HERO | `26` |

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `status_colors(status: str) -> tuple[str, str]` | 状态 → (前景色, 底色)，未知状态按未执行处理。 |
| `status_label(status: str) -> str` | 状态键 → 中文短标签，未知或空状态回退到"未知"。 |
| `danger_button_qss(padding: str \| None=None) -> str` | 危险操作按钮（删除）的实例级样式表，各处删除按钮共用这一份。 |

#### `status_label(status: str) -> str`

状态键 → 中文短标签，未知或空状态回退到"未知"。

取值来自 STATUS_LABELS（如 "running"→"执行中"）。

#### `danger_button_qss(padding: str | None=None) -> str`

危险操作按钮（删除）的实例级样式表，各处删除按钮共用这一份。

实例样式表会把 qfluent 自带按钮样式整体顶掉，四个状态必须写全——
缺哪态哪态就退回默认渲染、没有视觉反馈。

``padding``：给**不定尺寸**的按钮传 qfluent 按钮同款内边距
（"5px 12px 6px 12px"），高度才会跟旁边 qfluent 按钮一致；
定尺寸按钮（如任务表格 52×30）不传。

---

## `desktop.ui.toast`

源码：[`desktop/ui/toast.py`](../../desktop/ui/toast.py)

全局统一的 InfoBar 弹出工厂。

桌面端两套页面宿主——任务流程页（``pages/taskdetail``）与独立任务页
（``modules``）——都会弹「右下角、2.5 秒自动消失」的 qfluentwidgets InfoBar。
此前 ``TaskDetailPage._toast`` 与 ``ModulePage.toast`` 各写了一份逐字相同的
工厂，这里收成唯一实现：位置、时长、``kind`` 到 InfoBar 工厂方法的映射
只在这一处调，两边只是薄薄一层转发。

``kind`` 取 ``InfoBar`` 的类方法名（info/success/warning/error）；未知
``kind`` 兜底为 ``info``，调用侧不必先校验。

### 模块常量

| 名称 | 值 |
| --- | --- |
| DURATION_MS | `2500` |

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `show_toast(parent: QWidget, kind: str, title: str, content: str) -> None` | 在 ``parent`` 右下角弹一条 InfoBar。 |

#### `show_toast(parent: QWidget, kind: str, title: str, content: str) -> None`

在 ``parent`` 右下角弹一条 InfoBar。

``kind``：``InfoBar`` 的工厂方法名（info/success/warning/error），
未知值回落为 info。

⚠️ **同键去重**：同 parent + 同标题 + 同内容的 toast 还没消失时，再次
调用直接跳过（不再叠一条）。关闭时（``closedSignal``）从去重表摘除，
之后同样的话可以正常再弹。

⚠️ **只能在本宿主线程建 InfoBar**（2026-11-28）：worker 线程直接调过来时，
Qt 会刷 ``QObject: Cannot create children for a parent that is in a
different thread`` + ``Timers cannot be started from another thread``，
在 X11 下还会把 xcb 连接和 Qt 内部锁搅在一起（Windows 的 win32 后端对
这类越界宽容得多，所以那边看不出问题）。这里统一排队回宿主线程重放，
调用方即使搞错线程也不会把界面弄坏。

---

## `desktop.ui.widgets.combobox`

源码：[`desktop/ui/widgets/combobox.py`](../../desktop/ui/widgets/combobox.py)

与输入框同高的下拉框（自 ``desktop/ui/widgets.py`` 拆出）。

另有 :class:`GroupedComboBox`：下拉里带**分组标题**的版本（去底色算法用它按
分类摆放）。qfluent 的 ``ComboBox`` 是自绘的，分组标题不能只靠
``setItemEnabled(False)``——那样只是把字变灰，跟普通选项的差别只剩明度，用户
分不清（2026-11-24 用户报：「标题和选项只出了深浅颜色不同」）。所以这里给组标题
一个**独立的画法**：浅色底 + 加粗主色文字 + 上方分隔线。

### 模块常量

| 名称 | 值 |
| --- | --- |
| _HEADER_PROPERTY | `"comboGroupHeader"` |

### `class GroupedComboBox(ComboBox)`

下拉里可以带**分组标题**的下拉框。

用法与 ``ComboBox`` 一致，多两个方法：:meth:`add_group` 插一条不可选的组
标题，:meth:`add_option` 插一个可选项（值写进 itemData）。

⚠️ 组标题仍然 ``setItemEnabled(False)``：qfluent 只会因此不响应点击/不参与
键盘选择，而**外观由 delegate 接管**（不再显示成"灰掉的选项"）。取值路径上
仍要当心「第 0 项是标题」——调用方回落时请用 :meth:`group_header_indexes`
跳过它们。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(parent=None) -> None` | — |
| `add_group(text: str) -> int` | 插一条分组标题（不可选），返回它的下标。 |
| `add_option(label: str, value=None) -> int` | 插一个可选项；``value`` 写进 itemData（读出用 ``currentData()``）。 |
| `group_header_indexes() -> list[int]` | 组标题的下标（升序副本）。 |

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `combo_box(items: Iterable[str \| Sequence[Any]] \| None=None, width: int \| None=None) -> ComboBox` | 创建与输入框同高的下拉框（统一表单的行高节奏）。 |
| `grouped_combo(width: int \| None=None) -> 'GroupedComboBox'` | 建一个空的分组下拉框（尺寸口径与 :func:`combo_box` 相同）。 |

#### `combo_box(items: Iterable[str | Sequence[Any]] | None=None, width: int | None=None) -> ComboBox`

创建与输入框同高的下拉框（统一表单的行高节奏）。

直接在表单里 ``ComboBox()`` 会比同列的 ``LineEdit``/``SafeSpinBox`` 矮
6px（见 ``CONTROL_HEIGHT`` 的说明），所以下拉框一律用本函数建。

``items`` 传字符串序列时只填显示文案；传 ``(文案, 值)`` 二元组序列时
值写进 ``itemData``，读出用 ``currentData()``。``width`` 非空则固定宽度
（用于节点行这类需要横向对齐的窄列）。

#### `grouped_combo(width: int | None=None) -> 'GroupedComboBox'`

建一个空的分组下拉框（尺寸口径与 :func:`combo_box` 相同）。

内容用 ``add_group`` / ``add_option`` 填，见 :class:`GroupedComboBox`。

---

## `desktop.ui.widgets.constants`

源码：[`desktop/ui/widgets/constants.py`](../../desktop/ui/widgets/constants.py)

公共控件的尺寸/文本常量（自 ``desktop/ui/widgets.py`` 拆出）。

### 模块常量

| 名称 | 值 |
| --- | --- |
| CONTROL_HEIGHT | `33` |
| HELP_TOOLTIP_WIDTH | `26` |
| HELP_BUBBLE_WIDTH | `360` |

---

## `desktop.ui.widgets.cursor`

源码：[`desktop/ui/widgets/cursor.py`](../../desktop/ui/widgets/cursor.py)

按钮手型光标过滤器（自 ``desktop/ui/widgets.py`` 拆出）。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `install_button_pointer_cursor(app: QApplication) -> None` | 给整个应用的按钮启用 hover 手型光标（见 :class:`_ButtonCursorFilter`）。 |

---

## `desktop.ui.widgets.frames`

源码：[`desktop/ui/widgets/frames.py`](../../desktop/ui/widgets/frames.py)

卡片、面板、分隔线与红色虚线框（自 ``desktop/ui/widgets.py`` 拆出）。

### `class RedDashFrame(QWidget)`

控件外围的**红色虚线框**（鼠标穿透）：圈出"当前该做而没做的动作"。

谁在用（用户 2026-10-13）：第三步「提交本次任务」**预览成功但未提交**、
拼版面板「在流程中启用图片拼版」**可勾但没勾且左侧有可拼图**。

⚠️ 是**覆盖层**而不是样式表：qfluent 按钮的 qss 是整串 setStyleSheet
进去的，再 setStyleSheet 会把它抹掉（见 :func:`bold_button` 的说明）；
覆盖层只画框，控件本体分毫不动。
⚠️ 框**不贴身**（用户 2026-10-13：「线框高一些，不要紧贴着」）：四周
外扩 :data:`PAD` px。宿主**不是**无脑取直接父控件——按钮行那种布局
容器高度==控件高度，外扩后整个落在父控件边界外会被**裁剪得一行不剩**
（提交按钮的框"不显示"就是它）。:meth:`refit` 会沿祖先链向上找**第一个
装得下外扩框**的祖先当宿主；正常都停在滚动内容层里，随内容一起滚动
不会漂。
⚠️ ``WA_TransparentForMouseEvents``：框不挡任何点击。

⚠️ **要盯着整条祖先链，不能只盯目标**（用户 2026-10-23 报「切步骤节点
返回后，提交按钮的红框定位不准确」）：提交按钮在「检测版框 + 提交本次
任务」那一行里，**行本身**被父布局整体搬走后，按钮相对行没变 ⇒ 它收不到
Move，而框的宿主是行之上的祖先（紧身行装不下外扩框）⇒ 框停在旧位置。
提示行显隐（实测差 24px）、切步骤重排都会触发这条。所以这里在目标**和
它到窗口的整条祖先链**上装过滤器，任何一环挪动/缩放/显隐/布局失效都重适配。
同理，祖先被隐藏时框也必须跟着隐藏，否则会浮在别的步骤面板上（拼版伪
步骤整组藏掉执行按钮行，就是这种残留）。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(target: QWidget)` | — |
| `eventFilter(obj, event)` | Qt 事件过滤器。 |
| `set_wanted(on: bool) -> None` | 业务侧要求"亮/灭"：亮时按目标当前可见性决定是否真的显示。 |
| `refit() -> None` | 外扩 :data:`PAD` 重摆自己；沿祖先链找第一个装得下的宿主。 |
| `paintEvent(_event) -> None` | Qt 事件覆写：自绘控件外观（本项目控件不走样式表）。 |

### `class Card(QFrame)`

白底圆角卡片，可选描边与内边距。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(parent=None, padding: int=T.SPACE_LG, spacing: int=T.SPACE_MD, radius: int=T.RADIUS_LG, fill: str=T.SURFACE, border: str=T.BORDER, layout: str='v')` | layout="v"/"h" 选择内部盒方向；padding 同时作为四边内边距。 |
| `set_colors(fill: str \| None=None, border: str \| None=None) -> None` | 改底色/描边后立即重绘；传 None 表示该项保持不变。 |
| `paintEvent(event) -> None` | Qt 事件覆写：自绘控件外观（本项目控件不走样式表）。 |

##### `__init__(parent=None, padding: int=T.SPACE_LG, spacing: int=T.SPACE_MD, radius: int=T.RADIUS_LG, fill: str=T.SURFACE, border: str=T.BORDER, layout: str='v')`

layout="v"/"h" 选择内部盒方向；padding 同时作为四边内边距。

内部布局通过 ``self.box`` 暴露，调用方直接往里加控件。

### `class SurfacePanel(QWidget)`

白底容器：自己铺一层卡片白（``T.SURFACE``），用来盖住底色漏色。

为什么要自绘：参数面板把表单塞进 ``ScrollArea``，滚动区的 viewport 会刷
一层系统窗口灰（``#EFEFEF``），铺在白卡片上就是一块突兀的"灰砖"。
qfluent 的 ``enableTransparentBackground()`` 帮不上忙——它必须在
``setWidget()`` **之后**调用才作用到内容上，而且靠样式表接管整棵子树，
会把输入框一起刷成透明；``setPalette`` + ``autoFillBackground`` 也不行
（样式表 polish 时调色板会被重置回系统灰）。自绘不受这两条影响，也符合
本模块「基础视觉控件自绘、不靠样式表」的约定。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `paintEvent(event) -> None` | Qt 事件覆写：自绘控件外观（本项目控件不走样式表）。 |

### `class Divider(QFrame)`

水平分隔线（默认 1px）。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(parent=None, color: str \| None=None, thickness: int=1)` | 固定高、水平拉伸的水平分隔线。 |
| `paintEvent(event) -> None` | Qt 事件覆写：自绘控件外观（本项目控件不走样式表）。 |

##### `__init__(parent=None, color: str | None=None, thickness: int=1)`

固定高、水平拉伸的水平分隔线。

``color`` 缺省用最淡的 ``BORDER_SOFT``（好当"同一组里的轻分隔"）；
需要一眼看出"这是两段"时传 ``T.BORDER_STRONG`` 并给 ``thickness``。
参数面板里**不再用它分「识别版框 / 本页参数」**——用户 2026-11-16
说那条深色横线"太深、太宽"，改用固定高度的空白行（见
``panels/detect_panel.py``）。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `set_red_frame(target: QWidget, on: bool) -> None` | 给控件挂上/摘掉 :class:`RedDashFrame`（幂等；重复调用不重建控件）。 |

#### `set_red_frame(target: QWidget, on: bool) -> None`

给控件挂上/摘掉 :class:`RedDashFrame`（幂等；重复调用不重建控件）。

⚠️ 覆盖层挂在控件的**父控件**上（外扩画框），所以引用**不能**走
``target.findChild``（只搜子孙搜不到），钉在控件的动态属性里。
摘掉只是 ``hide()``：控件留着，下次要亮直接 show，省一次构造。

⚠️ **另存一份 Python 强引用**（``_red_dash_frame_ref``）：动态属性里只
留 C++ 指针，Python 包装器一旦被回收，再 ``property()`` 取回的就成了
基类 ``QObject``（没有 ``set_wanted``/``isVisible``，自测当场炸过）。

---

## `desktop.ui.widgets.header`

源码：[`desktop/ui/widgets/header.py`](../../desktop/ui/widgets/header.py)

面板标题与页头（自 ``desktop/ui/widgets.py`` 拆出）。

### `class PanelTitle(QWidget)`

控制面板的**大标题行**：加粗标题 + 圆圈问号说明按钮（步骤面板统一款）。

所有步骤面板的「大标题」统一走这一个组件（用户 2026-11-16：以
「检测版框」面板为基准——加粗大字 + 标题末尾挂问号；「图片拼版」
用 ``SectionTitle`` 当大标题属于风格跑偏）。说明文字（description）
不平铺占高度，全部收进问号按钮：hover 弹 ToolTip、点击弹 Flyout；
没有说明就不放问号。

``title_label`` / ``help_button``（无说明时为 ``None``）挂在实例上，
供宿主与自测按旧属性名访问。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(title: str, description: str='', parent=None)` | — |

### `class PageHeader(QWidget)`

页面头部：左侧标题 + 副标题，右侧操作区。

带一条底部分隔线，把页头和内容区分开——原来只有一行孤立的标题，
和下面的内容混在一起，层次不清。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(title: str, subtitle: str='', parent=None)` | 固定高 64px；右侧操作区通过 ``self.actions`` 布局添加按钮。 |
| `set_subtitle(text: str) -> None` | 设置副标题文案，空串则隐藏副标题行。 |
| `paintEvent(event) -> None` | Qt 事件覆写：自绘控件外观（本项目控件不走样式表）。 |

---

## `desktop.ui.widgets.help`

源码：[`desktop/ui/widgets/help.py`](../../desktop/ui/widgets/help.py)

问号帮助按钮与说明气泡（自 ``desktop/ui/widgets.py`` 拆出）。

### `class HelpButton(TransparentToolButton)`

问号帮助按钮：hover 弹 ToolTip 气泡，点击弹/收说明 Flyout。

各阶段面板（``StagePanel``）与「图片拼版」面板的标题旁都用它——
说明文字不再平铺在标题下方占高度，全部收进这个按钮。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(title: str='', description: str='', parent=None)` | — |

---

## `desktop.ui.widgets.indicators`

源码：[`desktop/ui/widgets/indicators.py`](../../desktop/ui/widgets/indicators.py)

状态胶囊、进度条、文字胶囊与空状态（自 ``desktop/ui/widgets.py`` 拆出）。

### `class StatusChip(QWidget)`

状态胶囊：圆点 + 文案 + 浅色底，用于表格里的阶段状态。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(text: str='', status: str='pending', parent=None)` | status 决定圆点与底色，取值见 theme.status_colors。 |
| `set_state(text: str, status: str) -> None` | 更新文案与状态色，并按新文案重算最小尺寸。 |
| `sizeHint() -> QSize` | Qt 覆写：建议尺寸。 |
| `minimumSizeHint() -> QSize` | Qt 覆写：最小建议尺寸。 |
| `paintEvent(event) -> None` | Qt 事件覆写：自绘控件外观（本项目控件不走样式表）。 |

### `class ProgressLine(QWidget)`

细进度条：圆角轨道 + 主色填充。

比 qfluent 的 ProgressBar 更克制（没有文字、没有内边距），
适合嵌在参数卡片里表示"这一步执行到多少页"。

**总量未知**（上限为 0）时自动切成"来回滑动"的未知态：并不是所有执行
一开始就知道总量（print 的合成阶段、拼版合成、detect 找齐框之前都是），
这时若还画一根不动的空条，用户会以为界面卡住了。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(parent=None, height: int=6)` | height 为轨道像素高度（默认 6）。 |
| `setRange(minimum: int, maximum: int) -> None` | 设置上限，并把当前值夹到 [0, maximum]；上限为 0 时归零（切未知态）。 |
| `setValue(value: int) -> None` | 设置当前值（超出上限时夹到上限）。 |
| `value() -> int` | 当前值。 |
| `maximum() -> int` | 上限（0 = 总量未知）。 |
| `ratio() -> float` | 完成比例（0.0~1.0）；尚未设置上限时返回 0.0。 |
| `is_unknown() -> bool` | 当前是不是"总量未知"的滑动态。 |
| `finish() -> None` | 走到终点（成功收尾时用）；总量未知时什么也不做。 |
| `refresh_animation() -> None` | 按当前可见性与上限重新启停动画（从隐藏切到显示时调一次）。 |
| `showEvent(event) -> None` | Qt 事件覆写：显示时刷新状态。 |
| `hideEvent(event) -> None` | Qt 事件覆写：隐藏时收尾。 |
| `paintEvent(event) -> None` | Qt 事件覆写：自绘控件外观（本项目控件不走样式表）。 |

##### `finish() -> None`

走到终点（成功收尾时用）；总量未知时什么也不做。

给上层一个**公开**的收尾入口，是为了不必伸手去摸 ``_maximum``——
进度行组件只该用这里与 :meth:`setRange` / :meth:`setValue`。

##### `refresh_animation() -> None`

按当前可见性与上限重新启停动画（从隐藏切到显示时调一次）。

单独开这个公开方法，是因为 Qt 的 ``showEvent`` 只在**控件自己**被
隐藏过再显示时才重入；父容器整块显隐（独立页初始只有输入区那种情形）
不保证触发它，滑块就会停在原地不动。

### `class Pill(QWidget)`

无圆点的文字胶囊（用于源文件名、计数等标签）。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(text: str='', fg: str=T.INK_SOFT, bg: str=T.SURFACE_SOFT, parent=None)` | fg/bg 分别是文字色与胶囊底色。 |
| `setText(text: str) -> None` | 更新文案并按新文案重算宽度。 |
| `text() -> str` | 返回胶囊当前文案。 |
| `sizeHint() -> QSize` | Qt 覆写：建议尺寸。 |
| `minimumSizeHint() -> QSize` | Qt 覆写：最小建议尺寸。 |
| `paintEvent(event) -> None` | Qt 事件覆写：自绘控件外观（本项目控件不走样式表）。 |

### `class EmptyState(QWidget)`

浅色空状态：图标 + 主文案 + 补充说明 + 可选提示。

原先各预览控件用的是深灰底 + 白字占位，面积大且显得像报错；这里
统一成浅底 + 灰色图标 + 说明文字，和"还没有内容"的语义一致。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(text: str, hint: str='', icon=None, parent=None)` | icon 传 FluentIcon，会渲染成 44px 灰色图标；hint 为空时该行不占位。 |
| `set_text(text: str) -> None` | 更新主文案。 |
| `set_hint(hint: str) -> None` | 更新补充说明；传空串则隐藏该行。 |

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `icon_pixmap(icon, size: int=24, color: str=T.INK_FAINT) -> QPixmap` | 把 FluentIcon 渲染成指定颜色的 pixmap（用于空状态插画）。 |

---

## `desktop.ui.widgets.stack`

源码：[`desktop/ui/widgets/stack.py`](../../desktop/ui/widgets/stack.py)

只按**当前页**报尺寸的 ``QStackedWidget``。

## 为什么需要

Qt 的 ``QStackedWidget`` 把**所有**页（包括当前隐藏的）的最小尺寸取最大值
作为自己的 ``minimumSizeHint``。于是「创建任务」页里"常规任务 / 聚合任务"
切换面板时，常规任务的滚动高度被更高的聚合任务页撑住：图上早就没内容了，
页面还能往下滚一大段空白；反过来切到聚合任务也拿不到它自己该有的高度。

这个控件在切换页时把隐藏页的尺寸贡献摘掉（只报当前页），并在
``currentChanged`` 时 ``updateGeometry()``，让外层滚动区的高度跟着当前页走。

### `class CurrentPageStack(QStackedWidget)`

``QStackedWidget`` + 「最小/建议尺寸只看当前页」。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(parent: QWidget \| None=None)` | — |
| `sizeHint() -> QSize` | Qt 覆写：建议尺寸。 |
| `minimumSizeHint() -> QSize` | Qt 覆写：最小建议尺寸。 |

---

## `desktop.ui.widgets.text`

源码：[`desktop/ui/widgets/text.py`](../../desktop/ui/widgets/text.py)

字体/颜色与文本类基础控件（自 ``desktop/ui/widgets.py`` 拆出）。

### `class SectionTitle(QLabel)`

控制面板里的分组小标题（比正文略重，前面带一条主色短竖线）。

所有步骤面板的「小分类/分块标题」统一走这一个组件（用户 2026-11-16：
「参考检测版框的『识别版框模式』这种风格样式，只是文字要大一些」）
——字号用 ``SIZE_LABEL``（14px，比正文大一号），别再各自用
``StrongBodyLabel`` 之类的另起一套。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(text: str, parent=None)` | 左侧预留 10px 给主色竖线，控件固定高 24px。 |
| `paintEvent(event) -> None` | Qt 事件覆写：自绘控件外观（本项目控件不走样式表）。 |

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `wrap_narrow(label: QWidget) -> QWidget` | 提示文案标签：自动折行，且**不向布局索取「单行完整宽度」**。 |
| `apply_to(widget: QWidget, size: int=T.SIZE_BODY, bold: bool=False, color: str \| None=None) -> QWidget` | 给控件统一设置字体与颜色（返回原控件，便于链式书写）。 |
| `bold_button(button: QWidget, bold: bool) -> None` | 把按钮文字加粗 / 还原（高亮用）。 |
| `mark_input_entry(button: QWidget) -> None` | 给「给这一步喂图片」这类**输入入口**按钮加**常驻红框**。 |

#### `wrap_narrow(label: QWidget) -> QWidget`

提示文案标签：自动折行，且**不向布局索取「单行完整宽度」**。

⚠️ 只开 ``wordWrap`` 不够：QLabel 默认水平策略 Preferred，布局仍按
**单行 sizeHint** 分配宽度——容器一被顶到宽度上限，文字就永远轮不到
折行，观感是"这行字把面板撑宽了"（用户 2026-12-01 截图：任务详情页
状态行「上游已重新执行…」把四步的控制面板全顶到上限）。水平 Ignored =
内容宽度不算进布局诉求，容器保持自己声明的舒适宽度，标签给多窄折多窄。

用在**容器限宽内的提示/状态文案**上；弹窗正文、独占一屏的横幅别用
（它们本来就该按内容要宽度）。

#### `apply_to(widget: QWidget, size: int=T.SIZE_BODY, bold: bool=False, color: str | None=None) -> QWidget`

给控件统一设置字体与颜色（返回原控件，便于链式书写）。

⚠️ **上色有两条路，按控件类型分流**：

- qfluentwidgets 的标签（``FluentLabelBase`` 子类：CaptionLabel / BodyLabel /
  StrongBodyLabel / TitleLabel / SubtitleLabel）**不读调色板**——它们用
  ``setStyleSheet("color: …")`` 自己画（``setTextColor``）。对它们只 ``setPalette``
  的话调色板里明明写着红色、**渲染出来仍是黑的**（2026-09-23 用户报「这个红色
  没有修改过来」就是这么来的）。所以必须走 ``setTextColor``。
- 原生 ``QLabel`` 仍走调色板（原来的做法；对它用样式表反而会牵连子控件，
  见模块头那段"样式表会把 QFrame 底色刷白"的教训）。

判据用 ``isinstance`` 而不是 ``hasattr(widget, "setTextColor")``：
``QTextEdit`` 也有同名方法，但它设的是"以后输入的文字颜色"，语义完全不同。

#### `bold_button(button: QWidget, bold: bool) -> None`

把按钮文字加粗 / 还原（高亮用）。

⚠️ **别用 ``setStyleSheet("…{font-weight:bold;}")`` 干这件事**：qfluentwidgets
给每个按钮的样式表是**整串 setStyleSheet 进去的**（约 7.6KB），里面有一条
``PushButton[hasIcon=true] { padding: 5px 12px 6px 36px; }`` —— 图标是
``paintEvent`` 手绘在左边 12px 处的，**全靠这 36px 左边距让居中的文字让开**。
整串替换后 padding 全没了，图标就画到文字上了（2026-09-23 用户报
「执行本步骤按钮中的图片显示在了文字上面」）。``setFont`` 只动字体，
不碰样式表；按钮 qss 里没有 ``font:`` 规则，所以控件字体生效。

#### `mark_input_entry(button: QWidget) -> None`

给「给这一步喂图片」这类**输入入口**按钮加**常驻红框**。

用户 2026-10-06："右上角的选择图片还可以选择目录，都是红色框住"、
"左下角输入图片和目录也用红色框住"。红框的作用是**标识入口**（一眼找到
该点哪儿喂图片），所以是**常驻**的，不随"缺不缺输入"变。

⚠️ **别和"缺输入才亮"的那套高亮混用**：详情页
``manifest._set_tool_highlight`` 是**动态**的（补上文件就灭），两套样式
互相覆盖——动态那套灭的时候会把常驻红框一起抹掉。同一个按钮上**只能**
选一套：要"入口标识"用本函数，要"缺什么提醒"用 ``_set_tool_highlight``。

⚠️ 用样式表而不是换 ``PrimaryPushButton``：那会让这一排工具按钮的
**尺寸**变掉（文字按钮比图标按钮宽），把页头撑变形（同 ``bold_button``）。

---

## `desktop.ui.window_size`

源码：[`desktop/ui/window_size.py`](../../desktop/ui/window_size.py)

窗口尺寸适配：把「默认尺寸」夹进当前屏幕的可用区域，并摆到合适位置。

背景（2026-10-01 用户报障「不最大化就显示不完整 / 被任务栏遮挡」）：
窗口尺寸一直是**逻辑像素的固定值**（主窗口 1440×920），既不看屏幕、也不看
系统缩放。实测这台机器 1920×1080 @125% → 逻辑屏 1536×864，减去任务栏后
**可用高度只有 824**：920 > 824，窗口底部（日志状态条、第四步按钮）永远
压在任务栏后面，非最大化下够不着。1366×768 或 150%/175% 缩放的机器更紧，
可用区域甚至**小于窗口的最小尺寸**——那种情况下用户连拖小都做不到。

规则（**只夹不涨**，屏幕够大时与改动前逐像素一致）：

1. 期望宽高先扣掉**窗口边框预留**（标题栏那 30 逻辑像素不算在客户端尺寸里，
   不扣就会出现"客户端刚好等于屏幕、却仍被标题栏顶出去"），再各夹到可用区域的
   :data:`FIT_RATIO`；
2. 最小宽高**跟着夹**——否则"可用高 672 < 最小高 720"时窗口被卡死，
   用户没有任何办法把它缩进屏幕；
3. 位置也一并摆好：有可见父窗口的弹窗居中到父窗口（Qt 的默认观感，这里
   显式写出来才夹得住），顶层窗口居中到屏幕可用区域；居中与夹紧都按**含边框**
   的外框尺寸算，最后再把外框夹回可用区域，免得 1440 宽的窗口在 1536 宽的屏
   上被系统摆出半截。

⚠️ 两个必须守住的边界：

- **只在构造那一刻算一次**，不做持续约束（不装事件过滤器、不重写
  ``resizeEvent``）。自测会显式 ``resize()`` 到指定尺寸
  （``tests/selftests/_context.py``），持续夹紧会让
  它们拿到别的尺寸，护栏随即失真。
- 拿不到屏幕信息时**原样返回、不做任何猜测**：宁可维持旧行为，也不要凭空
  给一个尺寸（离屏/无头环境下 ``primaryScreen()`` 可能为空）。

### 模块常量

| 名称 | 值 |
| --- | --- |
| FIT_RATIO | `0.95` |

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `available_area(reference=None) -> QRect \| None` | 参考控件所在屏幕的**可用区域**（已扣除任务栏）；拿不到返回 None。 |
| `fit_sizes(preferred: QSize, minimum: QSize \| None, area: QRect \| None) -> tuple[QSize, QSize \| None]` | 把期望尺寸与最小尺寸夹进 ``area``，返回 (客户端尺寸, 最小尺寸)。 |
| `apply_window_size(window, preferred: QSize, minimum: QSize \| None=None) -> QSize` | 把 ``window`` 设成「期望尺寸夹进屏幕可用区域」的样子，返回最终尺寸。 |

#### `fit_sizes(preferred: QSize, minimum: QSize | None, area: QRect | None) -> tuple[QSize, QSize | None]`

把期望尺寸与最小尺寸夹进 ``area``，返回 (客户端尺寸, 最小尺寸)。

纯函数（不碰 Qt 控件），便于直接断言边界；``area`` 为空时原样返回。

#### `apply_window_size(window, preferred: QSize, minimum: QSize | None=None) -> QSize`

把 ``window`` 设成「期望尺寸夹进屏幕可用区域」的样子，返回最终尺寸。

调用点全是各窗口 ``__init__`` 里原本写 ``resize()`` / ``setMinimumSize()``
的位置，一行换一行。

---

## `desktop.ui.wrap_row`

源码：[`desktop/ui/wrap_row.py`](../../desktop/ui/wrap_row.py)

一行放不下就把尾部「动作区」换到下一行的布局。

背景（2026-12-25 用户截图）：PDF 排版预览顶部是「版面编辑 / 打印效果 / 原图」
分段开关 +「撤销本页修改 / 下载本页图片 / 打印本页」三颗按钮，原来硬塞在一条
``QHBoxLayout`` 里。宽屏够放时没事，但窗口一窄（1440 宽的机器上右侧控制面板
一宽，或 1366×768 @125% 这种逻辑宽只有 ~1092 的屏）整行宽度小于控件最小宽
之和时，``QHBoxLayout`` 会把所有控件压到最小宽度以下：按钮互相叠字、开关的
各段文字也糊成一团。

规则：

- **宽屏不动**：一行放得下时与原来的 ``QHBoxLayout`` 逐像素一致——主控件
  （分段开关）贴左，``addStretch()`` 之后的动作按钮贴右、同一基线居中；
- **窄屏折行**：放不下时主控件独占第一行，动作按钮整体换到下一行并**左对齐**
  （与上方主控件左缘对齐，用户 2026-12-25 要求；贴右会显得悬空）；
  一行还放不下就继续按可用宽度贪心折行；
- **不索取整行宽度**：``minimumSize`` 只取「单个最宽控件」，不把容器撑宽——
  这是窗口被缩小后不再溢出的根据；高度经 ``heightForWidth`` 交给父布局按
  实际折行数分配（父布局必须支持 hfw，``QBoxLayout`` 默认支持）。

写法与普通布局一致::

    row = WrapRowLayout(spacing=T.SPACE_SM)
    row.addWidget(self.toggle)
    row.addStretch()                 # 此后的控件算「动作区」，靠右并在必要时折行
    row.addWidget(self.reset_button)
    parent_layout.addLayout(row)

### `class WrapRowLayout(QLayout)`

主控件 + 动作区的一行工具栏；放不下时动作区整体换到下一行。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(parent=None, spacing: int=6)` | ``spacing`` 为控件之间与折行后的行距（像素）。 |
| `addItem(item: QLayoutItem) -> None` | — |
| `addStretch(stretch: int=0) -> None` | 放一个水平伸缩项：它把当前位置分成「左侧主控件」与「右侧动作区」。 |
| `count() -> int` | — |
| `itemAt(index: int) -> QLayoutItem \| None` | — |
| `takeAt(index: int) -> QLayoutItem \| None` | — |
| `expandingDirections() -> Qt.Orientation` | — |
| `hasHeightForWidth() -> bool` | — |
| `heightForWidth(width: int) -> int` | — |
| `setGeometry(rect: QRect) -> None` | — |
| `sizeHint() -> QSize` | 首选尺寸 = 单行并排（宽屏形态）：父布局按它决定是否需要折行。 |
| `minimumSize() -> QSize` | 最小尺寸只取「最宽的单个控件」：折行后不需要整行宽度。 |

##### `addStretch(stretch: int=0) -> None`

放一个水平伸缩项：它把当前位置分成「左侧主控件」与「右侧动作区」。

动作区在宽屏时靠右；折到下一行后改为左对齐（见 ``_arrange``）。

---

## `desktop.utils.files`

源码：[`desktop/utils/files.py`](../../desktop/utils/files.py)

文件与目录相关的通用工具：哈希、自然排序、阶段输出清单、预览缓存键。

### 模块常量

| 名称 | 值 |
| --- | --- |
| THUMBNAIL_EDGE | `256` |
| PRODUCING_MARKER | `".producing"` |
| DATA_LOCATION_FILENAME | `"location.json"` |
| DATA_LOCATION_FILE_ENV | `"GUJI_LOCATION_FILE"` |
| DEFAULT_DATA_DIR_NAME | `"gujitools"` |
| LEGACY_DATA_DIR_NAME | `"guji"` |
| SINGLETASK_DIRNAME | `"singletask"` |
| _SAFE_CHARS | `"<>:"/\\\|?*"` |
| SINGLETASK_YOLO_EXPORT_NAME | `"yolo_export.json"` |
| UPDATES_DIRNAME | `"updates"` |

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `reveal_in_explorer(path) -> bool` | 在系统文件管理器里打开 ``path`` 的位置（2026-10-11 用户需求）。 |
| `reveal_dir(path) -> bool` | 导出收尾用：把 ``path`` **当目录**打开（不存在/不是目录都不弹）。 |
| `set_producing_marker(directory, on: bool) -> None` | 写/删「这个目录正有人在填」的在场标记（**永不抛**）。 |
| `task_extract_pages_dir(pdf_path) -> Path \| None` | 任务目录里**已提取的整页图**目录；不是任务目录里的源文件就返回 None。 |
| `user_config_dir() -> Path` | 本程序的**固定**配置目录（与数据根无关）。 |
| `data_location_file() -> Path` | 存储位置指针文件：``<用户配置目录>/location.json``（可用环境变量覆盖）。 |
| `default_guji_data_dir() -> Path` | 默认数据根：用户文档目录下的 ``gujitools``。 |
| `legacy_guji_data_dir() -> Path` | 旧版默认数据根：用户文档目录下的 ``guji``（仅升级迁移用）。 |
| `migrate_legacy_default_data_dir(new_dir=None, old_dir=None) -> Path` | 把旧默认目录 ``~/Documents/guji`` 改名为 ``~/Documents/gujitools``。 |
| `reload_guji_data_dir() -> Path` | 丢掉缓存、重新读一次指针文件（设置页改完位置/自测隔离时用）。 |
| `guji_data_dir() -> Path` | GUI 数据根目录：默认 ``~/Documents/gujitools``，可在设置页改成任意目录。 |
| `set_guji_data_dir(path) -> Path` | 把数据根改到 ``path``（原子写指针文件，并刷新进程内缓存）。 |
| `safe_dirname(name: str) -> str` | 把任意标题洗成能当目录名的一串（去掉非法字符、收敛空白）。 |
| `singletask_dir(func_key: str) -> Path` | 独立任务区下某个**独立功能**的目录：``<数据根>/singletask/<独立功能>``。 |
| `singletask_yolo_export_path(func_key: str) -> Path` | 独立任务页「导出YOLO标注」的记忆文件。 |
| `updates_dir() -> Path` | 程序更新目录：``<数据根>/updates``（安装包与"待安装"记录）。 |
| `pending_install_file() -> Path` | 「下好但还没装」的安装包记录：``updates/pending.json``。 |
| `migrate_legacy_singletask_dirs() -> list[str]` | 把按旧标题建的 ``singletask/<中文名>/`` 搬到新名（见 ``_LEGACY_SINGLETASK_DIRS``）。 |
| `migrate_legacy_singletask_thumbs() -> list[str]` | 把各独立功能散落的缩略图缓存搬进统一的 ``thumbnails/<用途>/``。 |
| `singletask_thumbnails_dir(func_key: str, book: str \| Path \| None=None) -> Path` | 独立功能的**页缩略图缓存**：``singletask/<独立功能>/thumbnails/pages[/<书>]``。 |
| `book_key(book: str \| Path) -> str` | 一本书在缓存目录里的唯一名字：``<文件名去后缀>-<大小>-<路径指纹前8位>``。 |
| `image_thumb_cache_path(func_key: str, image: str \| Path, edge: int=THUMBNAIL_EDGE) -> Path` | 一张**源图片**在 singletask 缓存里的缩略图路径。 |
| `image_thumbs_dir(func_key: str, edge: int=THUMBNAIL_EDGE) -> Path` | 一批**图片源**的缩略图缓存**目录**：``singletask/<独立功能>/thumbnails/images/<边长>``。 |
| `page_thumbs_dir(func_key: str) -> Path` | 独立拼图页的**页面效果缩略图实体**目录： |
| `extract_thumbs_dir(func_key: str, book: str \| Path, edge: int=THUMBNAIL_EDGE) -> Path` | 某个独立功能下**一本书**的序号口径缩略图目录。 |
| `extract_thumb_path(func_key: str, book: str \| Path, seq: int, edge: int=THUMBNAIL_EDGE) -> Path` | 第 ``seq`` 页（1 起始）的缩略图路径：``<序号4位补零>.jpg``。 |
| `thumb_map_path(func_key: str, book: str \| Path) -> Path` | 序号 ↔ 产物的映射表：``singletask/<独立功能>/thumbnails/<书>/map.json``。 |
| `default_open_dir() -> Path` | 文件对话框的默认打开目录：用户文档目录。 |
| `project_root() -> Path` | 项目根目录（`desktop` 包的上一级）。 |
| `package_dir() -> Path` | `desktop` 包目录（源码与打包后都可用）。 |
| `file_hash(path: Path, chunk_size: int=1024 * 1024) -> str` | 流式计算文件 SHA-256（分块读取，避免大 PDF 撑爆内存）。 |
| `copy_file_atomic(source: Path, target: Path) -> Path` | 把 source 复制到 target，**要么没有、要么完整**。 |
| `list_stage_images(directory: Path) -> list[Path]` | 某阶段输出目录中的图片（按页序自然排序，唯一排序键 |
| `image_files_fingerprint(directory: Path) -> dict[str, tuple[int, int]] \| None` | 目录里**每张图片**的 ``{绝对路径: (字节数, mtime_ns)}``；读不到目录返回 ``None``。 |
| `changed_images(before: dict[str, tuple[int, int]] \| None, after: dict[str, tuple[int, int]] \| None) -> list[str]` | 两次逐文件指纹之间**内容变了 / 新增**的图片路径（升序）。 |
| `dir_content_signature(directory: Path) -> tuple[int, int, int] \| None` | 目录里**图片文件**的目录级**内容指纹**：``(文件数, mtime 纳秒之和, 总字节)``。 |

#### `reveal_in_explorer(path) -> bool`

在系统文件管理器里打开 ``path`` 的位置（2026-10-11 用户需求）。

- ``path`` 是**文件**：打开它所在目录并**选中**该文件；
- ``path`` 是**目录**：直接打开这个目录。

⚠️ **按平台分流**（2026-12-01 用户在 Linux 上报「右键定位图片资源报错」；
原实现是纯 Windows 的）：Windows ``explorer /select,``；macOS ``open -R``；
Linux 先走 dbus ``FileManager1.ShowItems``（能选中），不行退 ``xdg-open``
只开所在目录。

返回是否真的发起了打开——路径不存在时为 ``False``，调用方不必再判存在性。

#### `reveal_dir(path) -> bool`

导出收尾用：把 ``path`` **当目录**打开（不存在/不是目录都不弹）。

⚠️ 与 :func:`reveal_in_explorer` 的差别只有一个"不存在就不弹"：
那个是"用户在界面上主动点某个已知文件/目录"，找不到就该当场报错；这个跑在
**导出完成回调**里，路径由本次导出刚刚算出（可能是 worker 线程回传的
统计值），不给用户弹一个"找不到"的失败框——导出明明成功了。

用户 2026-10-16：「导出成功后，打开相应的目录」。

⚠️ **跨平台**（2026-12-01，与 :func:`reveal_in_explorer` 同批）：以前是
裸 ``os.startfile``——Windows 专属，Linux 上 ``AttributeError``。现在统一
走 :func:`_open_directory`（``os.startfile`` / ``open`` / ``xdg-open``）。

#### `set_producing_marker(directory, on: bool) -> None`

写/删「这个目录正有人在填」的在场标记（**永不抛**）。

调用方：导入任务在**提交后台活之前**先立标记（主线程里几微秒，抢在
查看器 ``set_pdf`` 之前），后台 worker 收尾时撤掉；worker 自己渲染期间
也会重复立一次（幂等，防"提交了但 worker 还没跑到"的窗口）。

#### `task_extract_pages_dir(pdf_path) -> Path | None`

任务目录里**已提取的整页图**目录；不是任务目录里的源文件就返回 None。

⚠️ 为什么需要（2026-10-21）：生成 256px 缩略图最贵的不是"输出小"，而是
**解一页内嵌的 JPX**（4285×5736 实测 ~850ms）；而"提取图片"的产物是一张
2067×2767 的 **JPEG**，从它缩 256px 只要 **21ms**（JPEG 能在 DCT 域降采样）。
所以**已提取的页**再也不用回源文件渲——省掉 40 倍。

判据只认"源文件（PDF/DjVu）就在任务目录里"（导入后任务目录存的是源文件副本）：
拿用户原始下载文件时同级没有 ``stages/``，自然返回 None，行为不变。

#### `user_config_dir() -> Path`

本程序的**固定**配置目录（与数据根无关）。

Windows 用 ``%LOCALAPPDATA%\guji``；其它平台回落到 ``~/.guji``。
这里只放"数据根在哪"这类引导信息，不放任务数据。

⚠️ 目录名**刻意不改**成 ``gujitools``（2026-12-16 数据根改名时）：改了的话
老用户写在里面的存储位置指针（``location.json``）会找不到，自定义过
存储位置的用户升级后会莫名"丢"数据位置。保持原名零风险。

#### `migrate_legacy_default_data_dir(new_dir=None, old_dir=None) -> Path`

把旧默认目录 ``~/Documents/guji`` 改名为 ``~/Documents/gujitools``。

升级兼容口径（用户 2026-12-16）：

- 新目录已存在：直接使用新目录，旧目录原样保留（不合并、不删除）；
- 旧目录不存在：返回新目录（首次使用时由调用方创建）；
- 旧目录存在且改名成功：返回新目录；
- 改名失败（权限不足、目录被占用、跨卷等 ``OSError``）：
  **继续使用旧目录** ``guji``，保证旧数据仍可访问；
- 不抛异常（迁移失败不应阻止程序启动）。

参数可显式传入（自测用隔离目录）；省略时取当前用户的默认路径。

#### `guji_data_dir() -> Path`

GUI 数据根目录：默认 ``~/Documents/gujitools``，可在设置页改成任意目录。

位置指针见 :func:`data_location_file`；读一次后缓存，避免每个文件操作
都去碰磁盘（这个函数在 GUI 里调用非常频繁）。

⚠️ 升级迁移（用户 2026-12-16）：旧版默认目录 ``~/Documents/guji`` 存在时
先尝试改名为 ``gujitools``；改名失败（权限/占用）则继续使用旧目录 ``guji``，
数据照常可读可写。指针里若记的是旧默认目录，也按同一规则迁移并改写指针。

⚠️ 记录的目录**已经不存在**（比如移到移动硬盘后盘没插）时：
① 本次回落默认目录，不抛异常；② **把设置也改回默认目录**——否则每次启动
都要重新探测那个不存在的盘（用户 2026-11-06）。首次调用（启动流程里）就
把这两件事做完，后续调用直接走缓存。

#### `set_guji_data_dir(path) -> Path`

把数据根改到 ``path``（原子写指针文件，并刷新进程内缓存）。

⚠️ 只负责记录位置与建目录，**不搬数据**——迁移由
``desktop.settings.location.migrate_data`` 负责；调用方决定搬不搬。

返回规范化后的绝对路径。

#### `singletask_yolo_export_path(func_key: str) -> Path`

独立任务页「导出YOLO标注」的记忆文件。

用户 2026-10-16：「导出目录，和前缀都要保存下来，跟任务绑定」——任务流程
那一侧记在 ``tasks/<id>/ui.json``（见 ``desktop.store.ui_state``），独立
任务这一侧按**独立功能**记一份（名称 + 目录两个键），即
``<数据根>/singletask/<独立功能>/yolo_export.json``。

⚠️ 按独立功能记（而不是"每次导出"）：同一批图常要分几次导成不同前缀
（b1 / b2…）汇进同一个数据集根，每次都重填纯属折腾。

#### `pending_install_file() -> Path`

「下好但还没装」的安装包记录：``updates/pending.json``。

内容形如 ``{"tag": "v2.0.5", "path": …, "name": …, "sha256": …, "size": …}``。
下次点「检查更新」时若 tag 一致且文件还在，就直接给「立即重启安装」，不必重下。

#### `migrate_legacy_singletask_dirs() -> list[str]`

把按旧标题建的 ``singletask/<中文名>/`` 搬到新名（见 ``_LEGACY_SINGLETASK_DIRS``）。

**幂等**：目标已存在就跳过（只当新目录存在的老数据，不会来回搬）；旧目录
**不删**——里面可能有用户还在意的东西，误删不可恢复。

返回实际搬动过的目录名（给自测与日志用）。

#### `migrate_legacy_singletask_thumbs() -> list[str]`

把各独立功能散落的缩略图缓存搬进统一的 ``thumbnails/<用途>/``。

用户要求「缩略图目录统一在一个大的目录下面，然后大的目录下面有子目录」。
旧布局（2026-12-20 之前）是三种各写各的：

- ``singletask/<功能>/thumbs/<边长>/`` → ``thumbnails/images/<边长>/``
- ``singletask/<功能>/page_thumbs/`` → ``thumbnails/imposition_pages/``
- ``singletask/<功能>/thumbnails/<书>/`` → ``thumbnails/pages/<书>/``

**幂等、只搬不删**：目标已存在就跳过；单个目录搬不动（占用/权限）就留在
原地，下次启动再试。返回搬动清单（给日志/自测用）。

⚠️ 这里搬的都是**缓存**（删了也能重生成），所以即使某个目录搬不过去也
不会丢用户数据；真正要紧的 ``edited/``、``inserted/``、``preview/`` 不
在搬迁范围内（它们是独立功能的工作文件，不是缩略图）。

#### `singletask_thumbnails_dir(func_key: str, book: str | Path | None=None) -> Path`

独立功能的**页缩略图缓存**：``singletask/<独立功能>/thumbnails/pages[/<书>]``。

导入 PDF 时**立刻**渲染到这里（用户 2026-10-03："从上一层导入PDF，没有立即
提取缩略图"）。命中即复用，缺页才渲染——所以第二次打开同一本书几乎不花时间。

## 统一缩略图根（2026-12-20）

用户要求「缩略图目录统一在一个大的目录下面，然后大的目录下面有子目录」。
现在每个独立功能的缩略图都收在**一个** ``thumbnails/`` 下，按用途分子目录：

======================  ==========================================
``thumbnails/pages/``   PDF 整页渲染（按书分目录，按页号命名）
``thumbnails/images/``  图片源的单张缩略图（按边长分目录，按图键命名）
``thumbnails/imposition_pages/``  拼版合成后的整页效果图
======================  ==========================================

⚠️⚠️ **必须带 ``book`` 分一层目录**（2026-10-03 自测当场逮到）：缩略图文件名是
**页号**（``0001.jpg``…），而这个缓存目录是**所有书共用**的。不按书分开，A 书
第 1 页的缩略图会被当成 B 书第 1 页的命中缓存 ⇒ 翻页翻出**别本书的内容**。
（任务流程那边没事，是因为 ``tasks/<id>/thumbnails/source`` 一本书一个目录。）

目录名用 ``书名-大小-路径指纹前 8 位``：同名不同书靠指纹区分，同一本书改名后
仍能命中旧缓存。

⚠️ **只放缓存，不放产物**：模块页的输出目录仍然默认在源文件旁边
（:meth:`desktop.steps.spec.StepSpec.default_output`），别把用户已经习惯的
产物位置改掉。

#### `book_key(book: str | Path) -> str`

一本书在缓存目录里的唯一名字：``<文件名去后缀>-<大小>-<路径指纹前8位>``。

路径参与指纹：``D:/书/甲.pdf`` 与 ``E:/书/甲.pdf`` 同名同大小，但不是同一本书。

⚠️ 大小每次现取（``stat``），只有**路径摘要**走缓存：大小是键的一部分，
文件被替换后键必须跟着变（缩略图缓存靠它换代）。

#### `image_thumb_cache_path(func_key: str, image: str | Path, edge: int=THUMBNAIL_EDGE) -> Path`

一张**源图片**在 singletask 缓存里的缩略图路径。

``singletask/<独立功能>/thumbs/<边缘边长>/<book_key>.jpg``

用户 2026-10-03 定的口径：**所有独立任务的左侧都显示缩略图**，且缩略图
统一缓存在 ``~/Documents/gujitools/singletask`` 下（PDF 用
:func:`singletask_thumbnails_dir` 的按页编号那套，这里是按图文件本身）。

- **按图分文件**（不是按页号）：图片源的条目名五花八门（``1.jpg`` /
  ``右-01.png``…），按页号命名必然撞名，撞名就是**别人的图被当成本图的
  缓存**——与 PDF 那条护栏（``book_key`` 分目录）是同一个坑。
- **按边长分层**：``ThumbStrip.decode_edge`` 会随 dpr 变，1.5 倍屏要
  234px、小图要 156px。混在一个目录里，改一次 dpr 就会拿旧尺寸的缓存
  当命中（条目里发糊），所以边长进目录名。
- 键里带**大小与路径指纹**（复用 :func:`book_key`）：同名不同图靠它区分，
  同图改名后仍能命中旧缓存。

#### `image_thumbs_dir(func_key: str, edge: int=THUMBNAIL_EDGE) -> Path`

一批**图片源**的缩略图缓存**目录**：``singletask/<独立功能>/thumbnails/images/<边长>``。

与 :func:`image_thumb_cache_path` 是同一套规则的两种用法：那个给**单张图**
的缓存文件路径，这个给**目录**（一批图共用、或宿主需要"重渲一张"时交给
``ImageThumbCacheWorker``）。

⚠️ 目录**只按「独立功能 + 边长」分层**，不按单图键：单图键里带着大小与路径
指纹，拿它当目录名既很长，也会让"同一张图被编辑后尺寸变了"直接换目录
（旧缓存全成孤儿）。⚠️ 边长必须进目录名（``decode_edge`` 随 dpr 变）。

#### `page_thumbs_dir(func_key: str) -> Path`

独立拼图页的**页面效果缩略图实体**目录：
``singletask/<独立功能>/thumbnails/imposition_pages/``。

与 :func:`image_thumbs_dir`（页内**单张源图**的缩略图）各归各：这里放
按版面合成的**整页**实体——``page1.jpg`` 从第一页起数，映射数据（页号
↔ 文件 ↔ 内容签名）在同目录 ``index.json``（用户 2026-10-09：「缩略图
实体其实没有生成落地……组合成拼版图片应该另外放在一个目录中，直接
按照 page1 page2 命名，注意做好映射数据」）。任务流程那边写
``tasks/<id>/thumbnails/imposition_pages/``，两边不共用（2026-10-04
「singletask 和 taskdetail 不是一回事」）。

#### `extract_thumbs_dir(func_key: str, book: str | Path, edge: int=THUMBNAIL_EDGE) -> Path`

某个独立功能下**一本书**的序号口径缩略图目录。

``singletask/<独立功能>/thumbnails/<书>/<边长>/``

⚠️ 仍然**必须带 ``book`` 分一层**（与 :func:`singletask_thumbnails_dir`
同一条护栏）：文件名是**序号**，A 书第 1 页与 B 书第 1 页会撞名 ⇒ 翻出
别本书的内容。

#### `extract_thumb_path(func_key: str, book: str | Path, seq: int, edge: int=THUMBNAIL_EDGE) -> Path`

第 ``seq`` 页（1 起始）的缩略图路径：``<序号4位补零>.jpg``。

⚠️ 四位补零不是装饰，是**排序键**：``1.jpg`` 排在 ``10.jpg`` 前面，
缩略图条的顺序必须与产物序号一致（``collect_result_images`` 用自然排序）。

#### `thumb_map_path(func_key: str, book: str | Path) -> Path`

序号 ↔ 产物的映射表：``singletask/<独立功能>/thumbnails/<书>/map.json``。

记录 ``{"book":…, "pages": N, "seqs": [1,2,…]}``——``seqs`` 是**真实产出
的序号**（失败页不在其中）。它是缩略图与产物之间的唯一权威对照：左栏条目
按它与缓存文件对齐，缺号的地方不会出现"有缩略图却没产物"的幽灵条目。

#### `default_open_dir() -> Path`

文件对话框的默认打开目录：用户文档目录。

QFileDialog 传空串会回退到进程工作目录（打包后就是程序所在目录），
入口落在安装/项目目录很不合适；统一改从文档目录起步。目录不存在时
回退到用户主目录，再不行返回空 Path 由调用方保持空串行为。

#### `project_root() -> Path`

项目根目录（`desktop` 包的上一级）。

源码模式下 worker 子进程用 `-m desktop.worker` 启动，工作目录必须是
能解析出 `desktop` 包的那一级；用本函数取，避免依赖某个文件的层数
（文件挪一层就会算错）。

#### `package_dir() -> Path`

`desktop` 包目录（源码与打包后都可用）。

- PyInstaller：`desktop` 作为 PYZ 字节码存档存在，磁盘上没有真正的
  ``desktop/static/icon.png``；数据文件由 spec 的 ``datas`` 落到
  ``_internal/desktop/``，用 ``sys._MEIPASS`` 定位。
- 源码模式：``__file__`` 就在包内，直接取上一级。

#### `copy_file_atomic(source: Path, target: Path) -> Path`

把 source 复制到 target，**要么没有、要么完整**。

⚠️ 不能用裸 ``shutil.copy2(source, target)``：导入后的复制是在**后台
线程**里跑的，而详情页/PDF 预览随时会来看任务目录里的副本。直接往
target 写，复制途中它就 ``is_file() == True`` 了，读到的却是半截
PDF——渲染失败、甚至静默出一张残缺页。

所以先写同目录的临时文件，落盘后再 ``os.replace`` 原子改名。临时名带
.part 后缀，``glob("*.pdf")`` 之类的兜底查找也扫不到它。

⚠️ 临时名里要带 **pid + 线程号**：同一个副本可能被两个地方同时复制
（后台队列复制中，用户已经点进详情页 → ``ensure_source_copy`` 又复制
一遍）。共用一个临时名的话两边会交叉写同一个文件；各自写自己的临时
文件则内容相同，谁最后 replace 都对。

#### `list_stage_images(directory: Path) -> list[Path]`

某阶段输出目录中的图片（按页序自然排序，唯一排序键
``utils.sort_utils.natural_sort_key``；原这里的 ``natural_key`` 是
重复实现，2026-10-11 收口）。

#### `image_files_fingerprint(directory: Path) -> dict[str, tuple[int, int]] | None`

目录里**每张图片**的 ``{绝对路径: (字节数, mtime_ns)}``；读不到目录返回 ``None``。

回答的是"**哪几张**图片被更新了"。目录级聚合（:func:`dir_content_signature`）
只能说"这个目录里有没有东西变了"，说不清是哪几张——而要**按页**失效旧版面
（``print.json`` 的逐图 rect）与旧缩略图缓存，就必须精确到文件（用户
2026-10-18：「上一步更新了哪些图片要有记录」）。

⚠️ 只 ``scandir`` + ``stat``，**不解码**任何图片（第四步取图目录可能几百页）。
⚠️ 只看**图片后缀**：拼版合成落盘时会先写 ``.part`` 临时文件再原子改名，
把它算进来会让指纹在合成过程中抖动。

#### `changed_images(before: dict[str, tuple[int, int]] | None, after: dict[str, tuple[int, int]] | None) -> list[str]`

两次逐文件指纹之间**内容变了 / 新增**的图片路径（升序）。

- ``after`` 读不到（目录被删/权限）→ 空表：无从判断，宁可不动；
- ``before`` 为 ``None``（**第一次见到这个目录**，没有基线）→ 空表：没有
  可比的对象，第一次见面不能算"上一步更新了它"（否则一进任务就会把整目录
  报成"刚更新"，日志与缓存失效都会误伤）。

⚠️ **不看 mtime 单值、看 (大小, mtime) 整对**：重合成会把整批成品重写一遍
（mtime 全变），只有内容真的换了的那些页才是用户要清缓存的对象——大小变了
必然在列；大小没变而 mtime 变了（同尺寸重编码）也算更新（保守，清缓存无害）。

#### `dir_content_signature(directory: Path) -> tuple[int, int, int] | None`

目录里**图片文件**的目录级**内容指纹**：``(文件数, mtime 纳秒之和, 总字节)``。

回答的是"这批产物的**内容**变了没有"，**不是**"目录换没换"（那是路径字符串
的活儿）。下游步骤要刷新的判据里，两者都要：上游产物经常被**同名覆盖**——
拼版成品重合成（``stages/imposition/NNNN.png`` 重新写一遍）、单页重提取、
编辑器回写源图——路径一个字都没变，只有内容换了。只比路径，第四步的待打印
列表就会一直停在旧图上（用户 2026-10-18：「图片拼版图片发生变化，PDF排版不能
实时更新」）。

取 mtime **之和**而不是最大值：任何一个文件被重写都会改变和（最大值会被
"本来就是最新的那个"吃掉）。冲突概率极低（要两个文件同时改写且大小也在
和里抵消）。

⚠️ **"哪几张变了"要问 :func:`image_files_fingerprint`**，这个聚合指纹只够
判断"要不要重刷"。目录不存在 / 读不了返回 ``None``（调用方按"没有内容"处理，
与空目录互相区分：后者是 ``(0, 0, 0)``）。

---

## `desktop.utils.icon`

源码：[`desktop/utils/icon.py`](../../desktop/utils/icon.py)

窗口图标的圆角渲染。

图标的**形状由像素决定**——窗口标题栏/任务栏/Alt-Tab 都是 Windows 拿
Qt 给的位图去画，Qt 管不了圆不圆角。所以要在交给 ``setWindowIcon`` 之前
把源图裁成圆角，这样：

* 源图（``desktop/static/icon.png``）保持直角原图，**换图标不用手工修图**；
* 圆角比例只有一处定义（``ICON_RADIUS_RATIO``），与打包用的
  ``tools/make_icon.py::DEFAULT_RADIUS_PCT`` 保持一致；
* 同时往 QIcon 里塞多个尺寸帧——Windows 会按场景挑帧，避免它自己把
  295px 缩到 16px 时把圆角外的透明平均成半透明（浅色标题栏上会显出一圈淡边）。

### 模块常量

| 名称 | 值 |
| --- | --- |
| ICON_RADIUS_RATIO | `0.08` |
| MIN_CORNER_PX | `2.0` |
| _ALPHA_CUT | `140` |

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `effective_ratio(size: int, ratio: float=ICON_RADIUS_RATIO) -> float` | 按帧尺寸自适应圆角比例（16px 需 ~12.5% 才能真正裁掉四角）。 |
| `rounded_pixmap(source: QPixmap, size: int, ratio: float=ICON_RADIUS_RATIO) -> QPixmap` | 把源图等比居中裁成 ``size × size`` 的圆角图（圆角外透明）。 |
| `rounded_window_icon(path: Path \| str, ratio: float=ICON_RADIUS_RATIO) -> QIcon \| None` | 读取图片并生成圆角窗口图标；读取失败返回 None。 |

#### `rounded_window_icon(path: Path | str, ratio: float=ICON_RADIUS_RATIO) -> QIcon | None`

读取图片并生成圆角窗口图标；读取失败返回 None。

返回的 QIcon 内含 16~256 多帧，小帧已做 alpha 二值化。

---

## `desktop.utils.image_rotate`

源码：[`desktop/utils/image_rotate.py`](../../desktop/utils/image_rotate.py)

逐页图片的旋转（Qt 侧）。

旋转角口径统一由 ``utils.page_layout.normalize_page_rotation`` 决定
（(-180, 180]，顺时针为正）——版面编辑器、效果预览、单页导出都调这里，
避免各自 `QTransform` 转出不同方向。

PDF 侧（``functions/print.py``）用 PIL 的 ``rotate`` 实现同一套角度，
两边都是"绕中心转、按外接框扩图"，只是位图后端不同。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `rotate_image(image: QImage, degrees) -> QImage` | 按顺时针 ``degrees`` 旋转位图；0° 或空图原样返回。 |

#### `rotate_image(image: QImage, degrees) -> QImage`

按顺时针 ``degrees`` 旋转位图；0° 或空图原样返回。

``QImage.transformed`` 会按旋转后的包围盒自动调整尺寸/平移，不会裁掉
角上的像素（与 PIL 的 ``expand=True`` 同一语义）；SmoothTransformation
只在非直角角度才真正插值，直角转置是无损的。

---

## `desktop.utils.image_scaling`

源码：[`desktop/utils/image_scaling.py`](../../desktop/utils/image_scaling.py)

预览降采样：**分档折半 + 末档平滑**（界面里所有"大图缩成小图显示"共用）。

⚠️ 为什么不能一次缩到底：``QImage`` 的 ``SmoothTransformation`` 是双线性
采样，一次 8~10 倍缩小只取到目标像素附近的几个源像素，绝大多数源像素被
跳过——古籍扫描的细笔画、淡墨、飞白因此发虚/断笔，用户看到的就是
「原图放大看还行，预览页却糊」（2026-10-24 报障，PDF 排版页直接命中）。

分档做法：先每档只缩 2 倍（等效核接近箱式滤波，把细节"平均"下来而不是
跳采样），剩到目标 2 倍以内再做一次平滑收尾。代价是几十毫秒/张，只在
**换图/换档**时付一次（各调用方都各自带缓存）。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `smooth_downscale(image: QImage, longest_edge: int) -> QImage` | 把 ``image`` 等比降到**最长边 ≤ longest_edge**（只缩不放）。 |

#### `smooth_downscale(image: QImage, longest_edge: int) -> QImage`

把 ``image`` 等比降到**最长边 ≤ longest_edge**（只缩不放）。

- ``longest_edge <= 0`` 或空图：原样返回（调用方语义：不缩放）；
- 本来就比目标小：原样返回（绝不放大——放大只会更糊）；
- 否则分档折半到 2 倍以内，最后一次平滑缩到目标边长。

---

## `desktop.worker`

源码：[`desktop/worker.py`](../../desktop/worker.py)

Process entry for one GUI stage task (worker 子进程统一入口)。

The worker emits JSON Lines on stdout so the GUI remains independent from
heavy libraries. 阶段执行器按职责拆分在 desktop/stages/ 包：

- desktop.stages.events        事件输出 + print 拦截/进度解析
- desktop.stages.detect_stage  detect（YOLO 检测版框）+ detect_submit（裁图）
- desktop.stages.generic_stage 通用 CLI 阶段 + extract 渲染
- desktop.stages.print_stage   print（效果图合成 + 生成 PDF）
- desktop.stages.rembg_stage   rembg（整图去底色，直接落透明底成品）

本文件只负责进程初始化与阶段路由。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `main() -> int` | GUI worker 子进程入口：读取 --config 并按阶段路由执行。 |

#### `main() -> int`

GUI worker 子进程入口：读取 --config 并按阶段路由执行。

--config 为必填，指向一个 JSON 文件路径，解析后按 mode/stage 字段分派到
对应阶段执行器（detect/extract/print/rembg 等，未匹配则走通用
run_stage）。进程启动即启用 faulthandler 并统一 stdout/stderr 为 UTF-8，
以输出 JSON Lines 进度供 GUI 解析。返回阶段执行器的退出码。

⚠️ 启动期（读配置 / 解析 JSON / 路由之前）的异常一律转成 error 事件
+ stderr 堆栈，绝不让它变成"静默的退出码 1"（见 `_emit_fatal`）。
SystemExit 放行（argparse 的用法错误已经写到 stderr 了）。

---

## `desktop.workers.aggregate_ingest_worker`

源码：[`desktop/workers/aggregate_ingest_worker.py`](../../desktop/workers/aggregate_ingest_worker.py)

**聚合任务汇集**的后台 worker（绝不在主线程复制几百张图）。

聚合任务创建后要把它所有成员在起始节点上的产物按顺序复制进自己的任务
目录（见 :mod:`desktop.services.aggregate_ingest`）。一本古籍 300~600 页、
每页几百 KB，同步复制就是几十秒的界面冻结——所以固定放后台线程。

⚠️ ``store`` 是纯 Python（不 import Qt），可安全在子线程里用；``boxes.json``
/ ``sizes.json`` 的进程内缓存带 RLock（``store.annotations._DocCache``），
与界面线程并发读不会写坏。

### `class AggregateIngestWorker(QObject)`

把成员产物按成员顺序汇集进聚合任务（后台线程里跑）。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(store, task_id: str)` | — |
| `run() -> None` | — |

---

## `desktop.workers.copy_source_worker`

源码：[`desktop/workers/copy_source_worker.py`](../../desktop/workers/copy_source_worker.py)

后台补一份源文件副本（**绝不在主线程复制**）。

背景：导入后台任务会顺手把源 PDF 复制进任务目录，之后一切都用副本
（源文件在用户磁盘上会被移动/改名/删除）。但两种情况副本会缺：

1. 导入时复制失败（磁盘满/权限）；
2. 早期版本导入的老任务，压根没做备份。

老实现是在详情页 `set_task()` 里**同步**调 `ensure_source_copy()` 补——
一本 800MB 的书就是主线程卡住几秒到几十秒（用户报「进详情页要等一会」）。
现在改成：先照常用源文件显示，**延时几秒**后如果副本还是没出现，再由这个
worker 在后台线程里补一份；补的期间界面照常可用。

### `class CopySourceWorker(QObject)`

把源 PDF 原子复制到任务目录（后台线程里跑）。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(source: Path, target: Path)` | source 为源文件；target 为任务目录里的副本路径。 |
| `run() -> None` | 执行复制：失败只报 failed，不影响任务使用源文件继续干活。 |

### `class CopyFilesWorker(QObject)`

批量复制文件到目标目录（后台线程里跑；审计 D2）。

「插入图片」「下载 PDF」原先在主线程 `shutil.copy2`——一本 463MB 的 PDF
就把界面冻住整个复制时长。现在主线程只算好 (源, 目标) 对，这里逐对复制；
单个失败不中断整批（跳过并在结果里注明）。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(jobs: list[tuple[Path, Path]])` | — |
| `cancel() -> None` | 请求中止：**当前这个文件**复制完就收手（关窗/退出时由宿主调用）。 |
| `run() -> None` | — |

##### `cancel() -> None`

请求中止：**当前这个文件**复制完就收手（关窗/退出时由宿主调用）。

一批大文件（几百 MB）逐对复制要跑很久；不能中断的话线程等不到，
退出时仍在跑就有被析构的风险（见 worker_host）。

---

## `desktop.workers.data_package_worker`

源码：[`desktop/workers/data_package_worker.py`](../../desktop/workers/data_package_worker.py)

去底色数据包（``bookcontent*.onnx``）的**网络** worker：查版本 + 下载并切换生效。

与「检查更新」（``update_worker``）同族、同样走"直连 + 三个 gh-proxy 镜像并发
测速"，但**对象不同**：那边查的是程序自身的 GitHub Release，这边查的是**权重
仓库**（``zunkun/gujitrain``）``database`` release 里的 ``data.json``，并且要
**把权重文件真的下下来**（用户口径 2026-10-16：不要让用户自己去 GitHub 下载）。

⚠️ 落地口径（用户 2026-10-22）：下载下来的文件**保留发布名**
（``bookcontent-v105.pt``），**不改名**成 ``bookcontent.pt``；"哪一份生效"由
``bookcontent.version.json`` 的 ``name`` 决定（见 ``utils/data_package.py``）。
目录里因此会同时存在多份权重，只用一份。

⚠️ 两处**不照抄** ``update_worker``（用户 2026-10-16 报「数据包检查不对，线上是
101」，本机 v100、远端已发 v101 却报"已是最新"）：

1. **不按"最快"选线路，按"清单里的 version 最大"选**——release 资产地址是固定的，
   缓存命中的旧清单**一定更快**，按速度选就会系统性地选到旧版本（选择规则 =
   ``utils.data_package.pick_latest``，与在线兜底共用）；
2. **请求一律挂 :func:`_cache_bust` 的唯一参数**，把缓存副本作废、逼各路回源。

⚠️ **不能直接复用** ``update_worker.probe_mirrors``：它的 ``_fetch_one`` 校验
``tag_name``（release 字段），而 ``data.json`` 根本没有这个字段，会被判成
``bad_json``。所以这里自带一份"只要求是合法 JSON 对象"的探测（``_fetch_one``）。

``kind`` 词表与 ``desktop/ui/menu.py::FAILURE_REASONS`` 一一对应：

===============  ==================================================
``network``      连不上（断网、四个地址全不可达）
``not_found``    HTTP 404
``rate_limited`` HTTP 403 / 429
``bad_json``     响应不是合法 JSON / 缺 bookcontent 记录
``http:<code>``  其余 HTTP 错误码
``cancelled``    下载被用户取消（只在 :class:`DataDownloadWorker` 出现）
===============  ==================================================

### 模块常量

| 名称 | 值 |
| --- | --- |
| DOWNLOAD_TIMEOUT | `120.0` |
| RELEASE_WAIT | `8.0` |

### `class DataCheckError(Exception)`

检查数据包失败，``kind`` 是模块头词表里的分类串。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(kind: str)` | — |

### `class DataCheckWorker(QObject)`

子线程里跑一次 :func:`fetch_data_json`。

成功发 ``checked(dict)``，失败发 ``failed(kind)``。⚠️ ``run()`` 整体
try/except：异常逃出子线程会让线程静默死掉、界面永远停在"正在检查"。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(url: str \| None=None, timeout: float=TIMEOUT)` | — |
| `run() -> None` | 执行一次检查并通过信号回报结果（异常一律走 ``failed``）。 |

### `class DataDownloadWorker(QObject)`

子线程里把权重下载到本地，**校验通过后**才切换生效文件（用户 2026-10-16 / 10-22）。

严格顺序：

1. **下载**权重到 ``<权重目录>/bookcontent-v105.pt``（传输期用 ``*.part``，
   下完才改成发布名）；中途失败/取消**不留半截文件**。⚠️ 本地已有同名同 sha
   的文件就**不重复下载**（见 :func:`_existing_file`）；
2. **校验 sha256**：与 ``data.json`` 不符就删掉、报错——**不切换**；
3. **释放占用**（``_release_model``：关掉常驻 YOLO 服务，卸载内存里的模型、
   松开权重的文件句柄）；
4. **切换生效文件**：只改写 sidecar ``bookcontent.version.json``
   （``record_local_version``）指向新文件——**不再把新文件改名成
   ``bookcontent.pt``**（用户 2026-10-22：目录里可以留多个 pt，只有一个生效，
   旧版原地留着可回退）；
5. **重新加载**（``_reload_model``：把常驻服务重新热起来，内存引用指向新权重）。

信号：

* ``progress(int)``：0~100 的百分比；**-1** 表示总量未知（无 Content-Length）；
* ``stage(str)``：下载之后的阶段码（见 :data:`DATA_PACKAGE_STAGES`）；
* ``finished(dict)``：``{path, version, sha256, size}``（``path`` 是**发布名**
  文件的绝对路径，不是 ``bookcontent.pt``）；
* ``failed(str)``：分类串（``network`` / ``cancelled`` / ``http:<code>`` 等）。

⚠️ 先写 ``*.part`` 再改名：下载途中文件不能以最终名存在（否则 YOLO 服务/
检测进程可能读到**半截权重**）。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(url: str, info: dict \| None=None, dest=None)` | — |
| `cancel() -> None` | 请求取消（``WorkerHost.shutdown_workers`` 也会调它）。 |
| `run() -> None` | 执行下载并通过信号回报结果（异常一律走 ``failed``）。 |

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `probe_mirrors(url: str \| None=None, timeout: float=TIMEOUT) -> list[dict]` | **并发**测四条线路，返回按耗时升序的排名（每条含 ``reason``/``seconds``）。 |
| `fetch_data_json(url: str \| None=None, timeout: float=TIMEOUT) -> dict` | 经**最快线路**取 ``data.json`` 并规范化出 bookcontent 记录。 |

#### `probe_mirrors(url: str | None=None, timeout: float=TIMEOUT) -> list[dict]`

**并发**测四条线路，返回按耗时升序的排名（每条含 ``reason``/``seconds``）。

与 ``update_worker.probe_mirrors`` 结构一致，只是校验规则不同（见模块头）。
一条都没通时不抛异常，由 :func:`fetch_data_json` 依据排名归类报错。

⚠️ 取的是**挂了防缓存参数**的地址（见 :func:`_cache_bust`）：四条线路共用同一个
本次唯一的 ``t=``，让任何缓存副本都作废、逼各路回源。

#### `fetch_data_json(url: str | None=None, timeout: float=TIMEOUT) -> dict`

经**最快线路**取 ``data.json`` 并规范化出 bookcontent 记录。

四条全败或清单里没有合法的 bookcontent 记录时抛 :class:`DataCheckError`。
返回::

    {
      "info": {name, version, sha256, size, date},
      "asset_name": name,
      "download_url": 拼过**最优线路**前缀的权重地址,
      "mirror_prefix" / "mirror_label" / "seconds",
      "ranking": [{prefix, label, ok, seconds}, ...],
    }

⚠️ ``download_url`` 与 :func:`probe_mirrors` 用的是**同一次**测速结果里
**版本号最高**的那条（不再重测一遍），所以下载必然走"给出最新清单"的那条线路。
⚠️ 不是"最快"而是"最新"：会命中缓存的旧清单**一定更快**，按速度选就会系统性
地报成"已是最新"（见 :func:`_cache_bust`）。

---

## `desktop.workers.hash_worker`

源码：[`desktop/workers/hash_worker.py`](../../desktop/workers/hash_worker.py)

文件指纹（SHA-256）后台计算。

### `class HashWorker(QObject)`

后台计算单个文件 SHA-256 的 worker（QObject，运行于子线程）。

完成时发 finished(path, hash)，异常发 failed(message)；用于导入时
异步计算源文件指纹以做任务查重。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(path: Path)` | 待计算指纹的文件路径。 |
| `run() -> None` | 执行哈希计算并通过 finished 信号回报结果（异常走 failed）。 |

---

## `desktop.workers.image_list_worker`

源码：[`desktop/workers/image_list_worker.py`](../../desktop/workers/image_list_worker.py)

图片清单缩略图生成（用于阶段页面列表）。

### `class ImageListWorker(QObject)`

为一份图片路径清单生成缩略图（用于阶段页面列表）。

使用 QImageReader 的缩放解码，避免把原始分辨率扫描图整张解入内存。
effects 与 paths 对齐：非空时先按 area/border 规则合成效果再缩放
（用于 print 列表的效果预览）。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(paths: list[Path], edge: int=96, effects: list \| None=None, crops: list \| None=None)` | 构造图片清单缩略图 worker。 |
| `cancel() -> None` | 请求中止：**当前这张**做完就收手（关窗/退出时由宿主调用）。 |
| `run() -> None` | 逐图生成缩略图，发 thumbnail_ready(index, image, path)，结束发 completed。 |

##### `__init__(paths: list[Path], edge: int=96, effects: list | None=None, crops: list | None=None)`

构造图片清单缩略图 worker。

paths 为目标图片；edge 为缩略图最长边（默认 96）。effects/crops
与 paths 对齐：非空时先按 area/border 合成效果或按像素框裁剪，
再缩放到 edge（用于 print 列表效果预览）。

##### `cancel() -> None`

请求中止：**当前这张**做完就收手（关窗/退出时由宿主调用）。

逐图缩略图是长循环；不能中断的话 ``QThread.wait()`` 必然超时、线程
被摘出，退出时仍在跑就有被析构的风险（见 worker_host）。

---

## `desktop.workers.imposition_compose_host`

源码：[`desktop/workers/imposition_compose_host.py`](../../desktop/workers/imposition_compose_host.py)

拼版合成**子进程服务**的 GUI 侧包装（``ImpositionComposeProcess``）。

把 ``desktop/services/imposition/compose_proc.py`` 那个常驻子进程包装成
信号嘴脸，让 ``imposition_layout.compose``（``_compose_imposition_async``）
在"后台线程 worker"与"子进程服务"之间按环境开关切换时，其余代码一行不用改：

- :attr:`page_written` / :attr:`page_progress` / :attr:`finished` /
  :attr:`failed` 与 ``ImpositionComposeWorker`` 的信号**同名同参**
  （``finished(out_dir, count)``）；唯一差别是取消语义——
- ``cancel()``：进程内 worker 是"当前页做完就停"（协作标记），子进程这里是
  **直接 kill**。安全性靠两条既有保证：成品逐页**原子落盘**（写一半被杀不留
  半张 PNG——临时文件不叫 ``NNNN.png``，不会被第四步捡走）；每写完一页
  ``written`` 事件已即时送达 GUI 记进签名侧车，已写页下次不必重算。

服务是**常驻**的：进程活着就跨轮复用（整本合成动辄上百页、轮次频繁，每轮
重付 1~2s 解释器导入不值得）；kill 后下次 ``start()`` 惰性拉起。GUI 退出时
作业对象（``utils/proc_job``）连带收走子进程，``shutdown_all_workers`` 另有
显式 kill 兜底。

### 模块常量

| 名称 | 值 |
| --- | --- |
| ENV_SERVICE | `"GUJI_COMPOSE_SERVICE"` |

### `class ImpositionComposeProcess(QObject)`

一个常驻拼版合成子进程：起进程、写请求、解析事件流、取消。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(parent=None)` | — |
| `start(doc: dict, out_dir: str, only=None, background=None) -> None` | 发一个合成请求；服务没活着就先拉起（惰性）。 |
| `cancel() -> None` | 终止合成：kill 子进程（成品原子写 + 签名逐页已记，安全）。 |
| `shutdown() -> None` | 彻底收摊（关窗/退出）：kill 并释放进程对象。 |

##### `start(doc: dict, out_dir: str, only=None, background=None) -> None`

发一个合成请求；服务没活着就先拉起（惰性）。

上一轮还在跑时（GUI 侧单飞失守才会走到）：旧请求作废——直接重启
进程比等它收敛更可控（kill 不留坏数据，见模块 docstring）。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `compose_service_enabled() -> bool` | 拼版合成是否走子进程服务（默认开；环境变量可整体关掉）。 |

---

## `desktop.workers.imposition_page_thumb_worker`

源码：[`desktop/workers/imposition_page_thumb_worker.py`](../../desktop/workers/imposition_page_thumb_worker.py)

拼版**页面效果缩略图实体**的后台生成器。

用户 2026-10-09（0002 任务）：页面缩略图不再在内存里临时拼——**实体落盘**
（``pageN.jpg`` + ``index.json`` 映射）。本 worker 收一批
``{"index", "name", "signature", "page"}`` 任务，逐页从全尺寸源图合成整页
缩略图、原子写盘、逐页上报；UI 拿到就贴，重进任务直接命中实体零生成。

### `class ImpositionPageThumbWorker(QObject)`

逐页合成**整页**缩略图并落盘；每页就绪即发一次 :attr:`page_ready`。

合成在 worker 线程做（QImage/QPainter 画非界面图，线程安全——与
:class:`~desktop.workers.thumb_cache_worker.ImageThumbCacheWorker`
同一套做法）；只写 ``pageN.jpg``，**不碰** ``index.json``（映射数据
由主线程的 :class:`~desktop.components.imposition.page_thumb.PageThumbManager` 统一维护，同一文件永远只有一个写入者）。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(jobs: list[dict], out_dir: Path \| str, edge: int)` | — |
| `cancel() -> None` | 请求中止：在**下一页**之前退出（已写好的都在盘上，重进直接命中）。 |
| `run() -> None` | 逐页：合成 → 原子写盘 → 上报；单页失败跳过，不让整批停摆。 |

---

## `desktop.workers.imposition_worker`

源码：[`desktop/workers/imposition_worker.py`](../../desktop/workers/imposition_worker.py)

后台把图片拼版文档合成为成品页图（写 ``stages/imposition``）。

为什么要后台：版面拖动/删除会频繁触发重合成，而一页拼版要打开两张原图、
缩放、旋转、alpha 合成再编 PNG——几十页叠起来在主线程做就是明显卡顿。
合成只用 PIL，不碰 Qt，也没有共享可变状态，天然适合放线程里。

⚠️ 入参 ``doc`` 是**构造时的快照**（调用方先落盘再把文档交进来），worker 期间
用户又改版面不会写坏文件——最多是这一批略旧，下一批（防抖到期后再跑一轮）
会覆盖成最新。

### `class ImpositionComposeWorker(QObject)`

把整份拼版文档落成一页一张的成品图（后台线程里跑）。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(doc: dict, out_dir, suffix_for=None, only=None, background=None)` | doc 为拼版文档；out_dir 为目标目录（stages/imposition）。 |
| `cancel() -> None` | 请求中止：**当前这页**做完就收手（关窗/退出时由宿主调用）。 |
| `run() -> None` | 合成给定的拼版页；失败只报 failed，由宿主提示并落日志。 |

##### `__init__(doc: dict, out_dir, suffix_for=None, only=None, background=None)`

doc 为拼版文档；out_dir 为目标目录（stages/imposition）。

``suffix_for``：可选 ``(page) -> ".png" | ".jpg"``——**成品后缀随该页源图
走**（用户 2026-10-17：输入 png 出 png、输入 jpg 出 jpg）。任务流程传
``services.imposition.page_product_suffix``；不传 ⇒ 一律 PNG。

``only``：只重合成这几页（0 基页序下标）；``None`` = 全量。用户
2026-10-18：「只存储当前拼版的图片页」——版面只动了一页时不该把整本
重写一遍（一页要开两张原图 + 缩放 + 旋转 + alpha + 编码，几十页就是
好几秒，而用户盯着的是刚改的那一页）。

``background``：成品画布底色；``None`` = 白底（2026-12-16 用户：拼版
成品不再透明，写盘用白底；页面操作仍看得到底下那张图的透明叠加效果）。

##### `cancel() -> None`

请求中止：**当前这页**做完就收手（关窗/退出时由宿主调用）。

``WorkerHost.shutdown_workers`` 会先给每个 worker 调 ``cancel()`` 再
``quit()+wait()``；没有这个方法时，整本合成跑多久就得等多久，等不到
线程会被摘出，退出时仍可能在跑 → Qt 在析构 QThread 时 abort。

### `class ImpositionPagePreviewWorker(QObject)`

把**一页拼版**合成内存预览图（后台线程里跑，不落盘）。

给画布双击空白处的「左右组合预览」弹窗用：``page`` 是构造时的**快照**，
弹窗开着的时候用户继续拖版面不影响已经打开的这一张。信号口径与
``PreviewWorker`` 一致（``finished(int, QImage, str)`` / ``failed(int, str)``），
``ImageZoomDialog`` 的接线原样可用。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(page: dict, longest_edge: int=1600, background=None)` | ``longest_edge`` 是预览密度上限；**传 0 = 不缩**（全分辨率， |
| `run() -> None` | PIL 合成（services.imposition.compose_page）→ QImage → 缩到边长。 |

##### `__init__(page: dict, longest_edge: int=1600, background=None)`

``longest_edge`` 是预览密度上限；**传 0 = 不缩**（全分辨率，
右键空白处「编辑图片」用：编辑器要的是与落盘成品同一分辨率的图）。

``background``：合成画布底色（RGBA 四元组），语义与
``services.imposition.compose_page`` 一致；**None = 白底**（2026-12-16
起任务流程默认，成品不透明）。独立拼图页/任务流程预览也传白底——
与落盘成品口径一致（所见即所得）；透明底仅保留给低层兼容。

---

## `desktop.workers.pdf_render_service.api`

源码：[`desktop/workers/pdf_render_service/api.py`](../../desktop/workers/pdf_render_service/api.py)

对外 API：渲页 / 批量渲 / 页数 / 单页提取 / 预热（均为阻塞调用）。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `render_jpeg(pdf_path, page_index: int, edge: int, quality: int=70, fmt: str='jpg') -> bytes` | 渲一页并返回编码后的字节（**阻塞调用，只许在后台线程里用**）。 |
| `render_jpegs(pdf_path, pages, edge: int, quality: int=70, fmt: str='jpg', pages_dir=None) -> list[bytes]` | **并行**渲多页，按入参顺序返回（每页一条；失败的那页是空字节）。 |
| `render_stream(pdf_path, pages, edge: int, quality: int=70, fmt: str='jpg', on_page=None, pages_dir=None) -> None` | **并行渲多页，每渲好一页就回调**（``on_page(page, bytes)``）。 |
| `page_count(pdf_path) -> int` | PDF 页数（阻塞调用）。 |
| `extract_page(pdf_path, page_index: int, out_dir, zoom: float=1, ext: str='jpg', quick: bool=True, dpi: float=300) -> dict` | 单页「提取图片」落盘（阻塞调用）；返回 ``{ok, path, w, h, err}``。 |
| `prewarm() -> None` | **后台**把子进程池拉起来并预热（进任务详情页时调一次，幂等）。 |

#### `render_jpeg(pdf_path, page_index: int, edge: int, quality: int=70, fmt: str='jpg') -> bytes`

渲一页并返回编码后的字节（**阻塞调用，只许在后台线程里用**）。

缩略图用 ``edge=256, quality=70``；大图预览用 ``edge=视口边长, quality=80``。

#### `render_jpegs(pdf_path, pages, edge: int, quality: int=70, fmt: str='jpg', pages_dir=None) -> list[bytes]`

**并行**渲多页，按入参顺序返回（每页一条；失败的那页是空字节）。

为什么要"并行"这层：``render_jpeg`` 一次一页，池里的另外两个进程闲着，
整本缩略图就还是串行的 0.7s/页。批量路径（导入缩略图、查看器补页）走
这里，池内真正并发——3 个进程约 2.5~3 倍吞吐，且 GUI 依然一次都不冻。

⚠️ 只在**批量**时用：交互式单页（用户点一下要一页）用 ``render_jpeg``，
否则多出来的调度与 pickle 纯属浪费。

``pages_dir``：**已提取的整页图目录**（见 :func:`_child_render_jpeg`）。
给了它，已提取的页就从那张 JPEG 缩（21ms），不再解 JPX（850ms）。

#### `render_stream(pdf_path, pages, edge: int, quality: int=70, fmt: str='jpg', on_page=None, pages_dir=None) -> None`

**并行渲多页，每渲好一页就回调**（``on_page(page, bytes)``）。

⚠️ 与 :func:`render_jpegs` 的分工（2026-10-21 实测教训）：

- ``render_jpegs`` 是"整批一起交"，调用方只能**等整批回来**才写盘；
  一批 16 页 × ~1s ÷ 3 进程 = **5 秒多一张缩略图都不出现**——用户看到的
  就是"缩略图半天不出来"（比改之前还差，改之前的旧实现是逐页写的）。
- 本函数用 ``as_completed`` 把结果**积压即交付**：第一批 3 张 ~1s 就落地，
  之后滚动交付；总量与并行度完全不变。

回调在**调用线程**里执行（不是子进程），可以安全地写盘、emit Qt 信号。

#### `extract_page(pdf_path, page_index: int, out_dir, zoom: float=1, ext: str='jpg', quick: bool=True, dpi: float=300) -> dict`

单页「提取图片」落盘（阻塞调用）；返回 ``{ok, path, w, h, err}``。

⚠️ 走**独立的提取池**（``kind="extract"``）：它绝不排在缩略图/预览批次
后面——否则用户点一页提取时会看到"一直转圈"（见 ``EXTRACT_WORKERS``）。

#### `prewarm() -> None`

**后台**把子进程池拉起来并预热（进任务详情页时调一次，幂等）。

为什么需要：首次建池 + 每个子进程 import pypdfium2 约 1s。不预热的话，
这笔钱会落在"用户看到的第一张缩略图"上（进详情页先愣 1.5 秒）；预热之后
它和页面构建并行，用户感知不到。

⚠️ 绝不阻塞调用线程（它在 GUI 线程被调用），也绝不因为起不来而报错。

---

## `desktop.workers.pdf_render_service.constants`

源码：[`desktop/workers/pdf_render_service/constants.py`](../../desktop/workers/pdf_render_service/constants.py)

``pdf_render_service`` 的共享常量（子模块与 ``__init__`` 共用）。

### 模块常量

| 名称 | 值 |
| --- | --- |
| ENV_MODE | `"GUJI_PDF_RENDER"` |
| MAX_WORKERS | `3` |
| CALL_TIMEOUT_S | `60.0` |
| EXTRACT_WORKERS | `1` |
| POOL_FAILURE_LIMIT | `3` |

---

## `desktop.workers.pdf_render_service.pool`

源码：[`desktop/workers/pdf_render_service/pool.py`](../../desktop/workers/pdf_render_service/pool.py)

子进程池管理、运行计数与收尾（``pdf_render_service`` 的状态中心）。

### 模块常量

| 名称 | 值 |
| --- | --- |
| _START_METHOD | `"spawn"` |

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `offloaded() -> bool` | 渲染是否**真的**在子进程里做（宿主据此决定要不要"让出 GIL"的 sleep）。 |
| `workers() -> int` | 池大小（批量路径按它决定一批渲几页）。 |
| `stats() -> dict` | 运行计数（自测断言用）：``renders`` / ``extracts`` / ``page_counts`` / |
| `reset_stats() -> None` | 清零计数（自测用；不动池）。 |
| `shutdown() -> None` | 收掉子进程池（关程序/单测收尾）。 |

#### `stats() -> dict`

运行计数（自测断言用）：``renders`` / ``extracts`` / ``page_counts`` /
``fallbacks`` / ``mode`` / ``workers`` / ``pool_failures`` / ``start_method``。

#### `shutdown() -> None`

收掉子进程池（关程序/单测收尾）。

⚠️ 置 ``_closing`` 之后**不再建池**：关程序时还可能有后台线程在渲，
它会安静地退回进程内（≤1s 一页）而不是刷一条"子进程渲染失败"的日志。

---

## `desktop.workers.preview_worker.compose`

源码：[`desktop/workers/preview_worker/compose.py`](../../desktop/workers/preview_worker/compose.py)

效果区域合成：按 border 规则把检测框裁成多张预览图（纯 QImage 绘制）。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `region_canvas_specs(image_size: tuple[int, int], boxes: list, border_mm, dpi: int=300) -> list` | compose_region_output 的**纯几何**部分：返回 ``[(画布尺寸, sources)]``。 |
| `compose_region_output(image: QImage, boxes: list, border_mm, dpi: int=300) -> list` | 按 border 规则，把**每个检测框**裁成一张"效果预览图"。 |
| `compose_outputs_horizontal(outputs: list, gap: int=12) -> QImage` | 多张输出横向拼接为一张展示图（灰底间隔，便于区分各框输出）。 |

#### `region_canvas_specs(image_size: tuple[int, int], boxes: list, border_mm, dpi: int=300) -> list`

compose_region_output 的**纯几何**部分：返回 ``[(画布尺寸, sources)]``。

不碰位图——只依据图片**尺寸**（QImageReader 读文件头即可拿到）就能
算出每张输出画布的大小与贴图来源。第三步提交据此**预先算好输出
文件名**（张数 × 名称），再并行处理各页；规则仍然只有这一份。

**每个检测框各自一张输出画布**（框 + border）；无框时整页原图一张。

#### `compose_region_output(image: QImage, boxes: list, border_mm, dpi: int=300) -> list`

按 border 规则，把**每个检测框**裁成一张"效果预览图"。

**几何规则来自 utils.box_geometry**（与 functions/text_region.py 的 CLI
输出共用同一份实现），本函数只负责用 QImage 把布局画出来——这样规则
不会因数像素后端不同而被复制成两份。几何部分见 `region_canvas_specs`。

---

## `desktop.workers.preview_worker.constants`

源码：[`desktop/workers/preview_worker/constants.py`](../../desktop/workers/preview_worker/constants.py)

``preview_worker`` 的共享常量。

### 模块常量

| 名称 | 值 |
| --- | --- |
| PRINT_PREVIEW_TARGET_EDGE | `1600` |
| PRINT_PREVIEW_MIN_PX_PER_MM | `2.0` |
| PRINT_PREVIEW_MAX_PX_PER_MM | `8.0` |
| THUMB_YIELD_RATIO | `0.5` |

---

## `desktop.workers.preview_worker.doc_cache`

源码：[`desktop/workers/preview_worker/doc_cache.py`](../../desktop/workers/preview_worker/doc_cache.py)

共享文档缓存（本进程渲染兜底时才会真正用到；关文件句柄的唯一收口）。

### 模块常量

| 名称 | 值 |
| --- | --- |
| _PDF_DOC_CACHE_MAX | `2` |

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `close_cached_documents() -> None` | 关掉共享文档缓存里的全部文档，释放 Windows 文件句柄。 |

#### `close_cached_documents() -> None`

关掉共享文档缓存里的全部文档，释放 Windows 文件句柄。

⚠️ 删除任务/关闭文档前必须调用：缓存里的 Document 一直握着 PDF 文件，
Windows 上不先关掉，`rmtree` 会一直 PermissionError（store 的重试兜底
救不了"永远不关"的句柄）。会等到当前正在跑的那次渲染结束（≤几百 ms）。

---

## `desktop.workers.preview_worker.fonts`

源码：[`desktop/workers/preview_worker/fonts.py`](../../desktop/workers/preview_worker/fonts.py)

预览绘制用的字体选择（内容字与界面字分开取，与成品 PDF 同源）。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `qt_family_for_file(path: str) -> str \| None` | 按**字体文件**加载并取回 Qt 族名；失败返回 None。 |
| `preview_text_font(spec, px_per_mm: float) -> QFont` | 按 PrintTextSpec 与像素密度给出**已设好像素大小**的字体。 |

#### `qt_family_for_file(path: str) -> str | None`

按**字体文件**加载并取回 Qt 族名；失败返回 None。

为什么要按文件而不是按族名：PDF 侧（`utils.pdf_draw.build_font_chain`）
也是按文件注册字体的，两边用同一个文件才能保证「预览 = 成品」。按族名
查表在离屏/精简环境下会落空（那时 `QFontDatabase.families()` 几乎是
空的），预览就退回默认字体，与成品对不上。

#### `preview_text_font(spec, px_per_mm: float) -> QFont`

按 PrintTextSpec 与像素密度给出**已设好像素大小**的字体。

字体族走 ``_pick_content_font``（内容是标题 / 页码，仿宋优先）——与
``pdf_draw.register_fonts`` 取到的字体同一种，预览与成品才对得上。

⚠️ 不能直接用 ``setPointSizeF(spec.font_size_pt)``：那是固定像素大小，
而逐字步进是 ``char_h_mm × px_per_mm``（随密度缩放）。两处口径不同时，
密度一变小（第四步版面编辑画布把整页缩到可视区，≈2 px/mm，远小于效果
预览的 ≈5.4 px/mm），字仍是原大小、步进却按比例缩小 → **字叠在一起**。

统一口径后：字高 = 字号(mm) × 密度，与步进同源，任何密度下都不重叠，
且与成品 PDF 的真实字号（pt → mm）一致。

``spec.font`` 是用户为这段文字（标题 / 页码各自独立）指定的字体，
能解析到文件就按文件加载——与成品 PDF 用同一个字体文件。

---

## `desktop.workers.preview_worker.print_page`

源码：[`desktop/workers/preview_worker/print_page.py`](../../desktop/workers/preview_worker/print_page.py)

打印效果页合成：按 ``utils.page_layout.PrintPagePlan`` 画整页位图（内存，不落盘）。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `preview_px_per_mm(page_w_mm: float, page_h_mm: float, target_edge: int=PRINT_PREVIEW_TARGET_EDGE) -> float` | 按纸张尺寸给出效果预览的像素密度（px/mm）。 |
| `compose_print_page(image: QImage, plan, px_per_mm: float \| None=None) -> QImage` | 按 ``utils.page_layout.PrintPagePlan`` 合成"打印效果"位图。 |

#### `compose_print_page(image: QImage, plan, px_per_mm: float | None=None) -> QImage`

按 ``utils.page_layout.PrintPagePlan`` 合成"打印效果"位图。

**只画内存位图，不写任何文件**——第四步的效果预览就是它；真正生成
PDF 仍要走「生成PDF」按钮（functions/print.py）。

几何全部取自 ``plan``，而 ``plan`` 由 PDF 生成与预览共用，所以用户
按预览调好的边距/纸张/标题，与最终 PDF 必然一致。

---

## `desktop.workers.preview_worker.worker`

源码：[`desktop/workers/preview_worker/worker.py`](../../desktop/workers/preview_worker/worker.py)

``PreviewWorker``：整页大图 / 页缩略图（带磁盘缓存）的后台渲染 worker。

### `class PreviewWorker(QObject)`

渲染 PDF 某一页，或 PDF 全部页缩略图（带磁盘缓存）。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(path: Path \| str, page: int=0, longest_edge: int \| None=1200, thumbnails: bool=False, cache_dir: Path \| None=None, effect: dict \| None=None, print_spec: dict \| None=None, render_missing: bool=True, pages: list[int] \| None=None)` | 构造预览渲染 worker。 |
| `cancel() -> None` | 请求中止。 |
| `run() -> None` | 按构造参数渲染单页大图或批量页缩略图，发出 finished/thumbnail_ready。 |

##### `__init__(path: Path | str, page: int=0, longest_edge: int | None=1200, thumbnails: bool=False, cache_dir: Path | None=None, effect: dict | None=None, print_spec: dict | None=None, render_missing: bool=True, pages: list[int] | None=None)`

构造预览渲染 worker。

PDF 渲染第 page 页（最长边 longest_edge，0 表示不缩放）；
thumbnails=True 时渲染全部页缩略图到 cache_dir（命中则复用缓存）。
effect 为去底色合成参数 {boxes, border}，仅对单图生效。
print_spec 为第四步「打印效果」参数
{"args": print 参数, "index": 0-based 页序, "total": 总页数, "name": 文件名}，
非空时把图片按 utils.page_layout 的几何排进一张纸（仅内存，不落盘）；
另可给 "target_edge"：按该边长反推像素密度**重新排版**（标题/页码是
重新绘制的，放到 4000px 依然锐利）。⚠️ 这个密度应当**高于屏幕需求**
（超采样）——Qt 一次大比例缩小的质量明显差于分两档温和缩放，实测
「合成 3000px」的锐度接近理论理想，而「合成 = 显示尺寸」反而最糊。
密度的上限由 compose_print_page 夹住（不超过源图原生密度）。
⚠️ 给了 target_edge 时，longest_edge 应传 0（画布已按该密度合成，
再缩一次纯粹白扔细节）。

`render_missing=False`：**只读缓存，不渲染缺页**。给「另一个生产者
正在填这个缓存目录」的场景用（导入后台任务在逐页写缩略图）——两边
各跑一遍全量渲染等于把工作量翻倍，而且两个 PyMuPDF 循环会互相抢
GIL，界面直接冻住（2026-09-25 实测）。
`pages`：只处理这些页（None = 全部）；配合 render_missing=False 就是
「只把我还没有的那几页从缓存里读出来」。

##### `cancel() -> None`

请求中止。

批量缩略图（整本几百上千页）会在**下一页开头**退出——已经渲好的页都已
落盘，重进会命中缓存，不会白干。单页渲染不可中断（一次 get_pixmap
只有 ~160ms，等它一下比打断安全）。

---

## `desktop.workers.rembg_live_worker`

源码：[`desktop/workers/rembg_live_worker.py`](../../desktop/workers/rembg_live_worker.py)

单页实时去底色的后台 worker（任务详情第三步「改参数 / 翻页」专用）。

只负责**计算 + 写到宿主给的目录**，落点由宿主决定（``rembg_live._live_output_dir``）：

- 本步**已成功执行过** ⇒ 直接覆盖 ``stages/rembg[~节点]/<页名>.png``（并刷第
  四步缩略图）——这是"更新这一页"，下游立即可见；
- **还没执行过** ⇒ 只写草稿 ``preview/rembg[~节点]/``，不碰正式产物（下游此时
  本来就没有输入）。

结果通过 token 回传，宿主据此丢弃"已经过期的"结果（用户连拖两次滑块时，
慢的那次回来得晚，不能覆盖新的）。

### `class RembgLiveWorker(QObject)`

一次性 worker：单页去底色 → 写宿主给的落点（草稿或正式成品）。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(image_path: str, args: dict, out_dir: str, thumb_dir: str \| None, token: object) -> None` | — |
| `cancel() -> None` | 请求放弃计算。 |
| `run() -> None` | 线程入口：算完发 finished，异常发 failed（不抛到线程外）。 |

##### `cancel() -> None`

请求放弃计算。

⚠️ 老实说：**只有还没进 ``run()`` 时才有用**（置位后 run 直接发空结果）。
已经开始的这单会把 ``render_page`` 算完——里面有 PIL 解码/PNG 编码，
没有安全的打断点；宿主的 token 守卫负责丢掉过期结果。真正防"多单叠着
抢 CPU"的是宿主那边的 ``_live_busy`` 闸，不是这里。

##### `run() -> None`

线程入口：算完发 finished，异常发 failed（不抛到线程外）。

⚠️ 取消路径也必须发终态信号，否则线程事件循环永不退出。
⚠️ ``QThread.run()`` 必须 try/except：异常逃出线程＝"点了没反应"。

---

## `desktop.workers.rembg_transparent_worker`

源码：[`desktop/workers/rembg_transparent_worker.py`](../../desktop/workers/rembg_transparent_worker.py)

后台把一批**白底图**转成透明底副本（singletask 缓存区，原图不动）。

给独立拼图页用：源清单来自带 ``singletask-rembg`` 标记的导出目录时，
拼版前先把这些白底图转成透明底副本（判据与编码见
``desktop.services.rembg_export``，复用 ``utils.transparent_png``）。
几百页的去底导出逐张解码+重编码在主线程做就是卡死，必须放线程。

### `class RembgTransparentWorker(QObject)`

逐张把白底图转成透明底副本；单张失败不拖垮整批。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(sources: list[str])` | ``sources``：需要转透明的源图路径（带标记目录里的那批）。 |
| `cancel() -> None` | 请求中止：**当前这张**做完就收手（关窗/退出时由宿主调用）。 |
| `run() -> None` | — |

##### `cancel() -> None`

请求中止：**当前这张**做完就收手（关窗/退出时由宿主调用）。

几百页逐张解码+重编码要跑很久；不能中断的话 ``QThread.wait()`` 必然
超时、线程被摘出，退出时仍在跑就有被析构的风险（见 worker_host）。

---

## `desktop.workers.render_lock`

源码：[`desktop/workers/render_lock.py`](../../desktop/workers/render_lock.py)

PDF 页渲染的**单飞锁**：全进程同一时刻只允许一个 PDFium 页渲染。

⚠️ 现状（2026-10-21 起）：渲染已经**搬到子进程**（``pdf_render_service``），
这把锁现在只保护"**进程内兜底**"那条路——子进程池起不来、或
``GUJI_PDF_RENDER=inproc`` 时，渲染仍在 GUI 进程里做，就必须持这把锁
（见 ``pdf_render_service._inproc_render_jpeg``）。出进程时锁是空转的。

⚠️ 为什么当时单独成模块（不放在 ``preview_worker`` 里）
    导入后台任务（``source_thumbnails_worker``）也要用这把锁，而
    ``preview_worker`` 是 500+ 行的重模块（还带着第四步效果合成的整套依赖）。
    从它 import 会把这些依赖拖进**启动路径**——`desktop/workers/__init__.py`
    的惰性导出正是为了避免这件事。所以锁放在这个零依赖的小模块里，谁都能引。

⚠️ 历史：它当初存在的理由是"渲染全程攥 GIL 105~180ms，两个渲染并行就互相抢"。
    那把锁只能压**并发**、压不掉**单次**——一页 JPX 扫描件（4000×6000）实测
    ~850ms，GUI 在这 850ms 里一次都拿不到时间片。真正的解法是换进程，见
    ``desktop/workers/pdf_render_service.py`` 的模块说明。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `single_flight() -> threading.Lock` | 取单飞锁。用法：``with single_flight(): ...渲染一页...``。 |

#### `single_flight() -> threading.Lock`

取单飞锁。用法：``with single_flight(): ...渲染一页...``。

⚠️ 只把**渲染本身**（load_page + get_pixmap + tobytes）包进锁：写盘、
``QImage.fromData``、让出 GIL 的 sleep 都放锁外——否则别的渲染请求要陪着
等 I/O，锁的粒度就过粗了。

---

## `desktop.workers.serial_jobs`

源码：[`desktop/workers/serial_jobs.py`](../../desktop/workers/serial_jobs.py)

串行后台任务队列：同一时刻只跑一个 job，且**等界面画完再开工**。

## 为什么必须串行

导入 PDF 后要跑「复制源文件 + 渲染整本缩略图」，那是 PyMuPDF 的密集 C 调用。
原先每次导入都起一个线程、且不设上限，多个渲染线程同时跑就会争抢 GIL，
主线程的每一次文件操作都被排到 GIL 队列后面：

| 并发渲染线程 | 0 | 1 | 4 | 8 | 15 |
|---|---|---|---|---|---|
| 主线程 `create_task` 中位 | 5.5ms | 98ms | 216ms | 608ms | **1500ms** |

对照实验排除了磁盘因素：后台**纯写盘**（狂写 8KB 文件、期间落盘 1110 个文件）
对主线程 0 影响（stat 0.09ms、读 3KB 0.11ms、写 0.7ms）——是 GIL/线程调度，
不是 I/O、不是 fsync、也不是 tasks.json 的体积。串行 + 每页让出 GIL 后
主线程回到 16ms（脚本见 ``.workbuddy/perf/``）。

## 为什么还要「扣住不放行」

列表出现新行必须读 N 个任务的 runs.json。无争抢时 18 个任务只要 7.5ms；
一旦和渲染线程撞上，每个文件操作都要等 GIL，实测「导入 → 看见新行」从
0.2s 变成 0.5~2.5s。所以新 job 提交后先**扣住**，等页面把列表画完调
``release()`` 再开工；同时留一个超时兜底，信号丢了也不会永远不干活。

### `class JobWorker(Protocol)`

排队器对 worker 的**鸭子类型契约**（结构化子类型）。

为什么用 Protocol 而不是真基类：各 worker（``SourceThumbnailsWorker`` /
``HashWorker`` / ``CopyFilesWorker`` …）本来就都是独立的 ``QObject`` 子类，
信号签名各不相同（``finished(str)`` / ``finished(str, int)`` …），硬拉一个
基类只会污染它们。而排队器真正用到的只有这几项——``moveToThread`` /
``run`` / 那几个信号 / 可选的 ``cancel`` 与 ``wait_copy``，都是既有实现里
已经满足的。

⚠️ 写成 ``QObject`` 时类型检查器只会看到基类那套 API，``worker.run`` /
``worker.finished`` 这些就全成了「未知属性」——这就是本协议存在的意义。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `moveToThread(thread: QThread, /) -> bool` | — |
| `deleteLater() -> None` | — |
| `run() -> None` | — |

### `class SerialJobQueue(QObject)`

把一次性后台 job 串成一条队列，并支持「界面画完再放行」。

用法：``submit(worker, label, on_warning=..., on_failed=...)`` 排队，
``release()`` 放行，``shutdown()`` 收尾。

进度信号（job_started / progress / job_finished）供页面显示「正在导入」
提示条：整本缩略图可能要跑几十秒，用户必须看得到它还在干活。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(owner: QObject)` | owner 为宿主 widget（主线程）；线程与中继都挂在它下面。 |
| `submit(worker: JobWorker, label: str='', on_warning=None, on_failed=None, tag: str \| None=None) -> None` | 排队一个 job；等 ``release()``（或超时）后按提交顺序执行。 |
| `release() -> None` | 界面画完了：放行排队中的 job（重复调用无副作用）。 |
| `running_count() -> int` | 正在跑的 job 数（0 或 1）。 |
| `pending_count() -> int` | 排队中的 job 数。 |
| `current_label() -> str` | 正在跑的 job 的名字（没在跑就是空串）。 |
| `busy() -> bool` | 还有 job 在跑或排队。 |
| `cancel_tag(tag: str \| None, wait_ms: int=3000) -> bool` | 取消某个 tag（任务）名下的活：丢掉排队的、让在跑的收手并等它。 |
| `shutdown(wait_ms: int=800) -> None` | 退出收尾：停表、丢弃排队的活、让当前 job 尽快退出。 |

##### `submit(worker: JobWorker, label: str='', on_warning=None, on_failed=None, tag: str | None=None) -> None`

排队一个 job；等 ``release()``（或超时）后按提交顺序执行。

`tag` 给这个 job 打归属标记（本项目传 task_id），供 `cancel_tag` 精确
取消"某个任务的活"——删任务时必须先停掉它自己的后台导入，否则
`rmtree` 会撞上正在写的文件（见 `cancel_tag`）。

##### `cancel_tag(tag: str | None, wait_ms: int=3000) -> bool`

取消某个 tag（任务）名下的活：丢掉排队的、让在跑的收手并等它。

⚠️ 为什么需要它（2026-09-26 审计）：`delete_task` 只关预览缓存就删目录，
不管该任务**自己的**后台导入（复制源文件 + 渲染整本缩略图，2400 页要
69s）。`rmtree` 撞上正在写的文件 → 重试 8 次后失败，用户看到
「文件正被占用」；更糟的是删完后台线程还按旧路径继续写。

返回 True 表示该任务名下的活已经全部停下（可以安全删目录）；
False 表示超时仍未收手（调用方应告知用户稍后重试，别硬删）。

##### `shutdown(wait_ms: int=800) -> None`

退出收尾：停表、丢弃排队的活、让当前 job 尽快退出。

当前 job 的 ``cancel()`` 让它在下一次循环检查时收手（整本可能几千页，
不能傻等）；随后 ``quit()`` 结束线程事件循环。

---

## `desktop.workers.source_thumbnails_worker`

源码：[`desktop/workers/source_thumbnails_worker.py`](../../desktop/workers/source_thumbnails_worker.py)

导入后的一次性后台准备：**保住源文件副本 + 逐页渲染缩略图**。

命名与 PDF 预览查看器的页缩略图缓存一致（{page}.jpg，0 起始），
预览打开时直接命中缓存，不再重复渲染；该目录永不清理。

⚠️ 顺序：**缩略图先行、复制并行**（2026-09-25 改）
    原先「先复制 802MB、再从副本渲染缩略图」是串行的。复制本身不慢
    （SSD 实测 0.73s / 794MB），但慢盘上它可能是几十秒；而这段时间里
    用户已经点进详情页、要看的就是缩略图——他等的是**缩略图**，不是副本。
    现在：复制丢进独立线程（纯 I/O，不占 GIL），缩略图**立刻从源文件**
    开渲，首批（一屏可见量）先出；首批做完再等副本落地，后续页改从副本
    继续渲染（源文件之后被挪走/删掉也不影响剩下的页）。

⚠️ 为什么要每页让出 GIL
    PyMuPDF 渲染一页扫描件（5000×4400 的内嵌 JPEG）要 ~160ms，而且这
    160ms 里几乎一直持有 GIL：实测另一线程每 1ms 的心跳被拖到 175ms，
    只让 3ms 的话主线程只拿到 ~2% 的时间片——用户看到的正是「导入期间
    整个界面卡住」。现在让出量**按刚花掉的耗时成比例**（×0.5，上限 60ms），
    界面拿到约 1/3 的时间片；代价是整本渲染慢约 50%，而它是纯后台活。

### 模块常量

| 名称 | 值 |
| --- | --- |
| FIRST_SCREEN_PAGES | `16` |
| PREFETCH_PAGES | `24` |
| BATCH_PAGES | `8` |
| BATCH_GAP_MS | `120` |
| GIL_YIELD_RATIO | `0.5` |
| GIL_YIELD_MIN_MS | `3` |
| GIL_YIELD_MAX_MS | `60` |
| MIN_THUMB_BYTES | `512` |
| FINAL_COPY_WAIT_S | `5.0` |

### `class SourceThumbnailsWorker(QObject)`

导入 PDF 后渲染全部页面缩略图（256px，与预览查看器缓存一致）。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(pdf_path: Path, out_dir: Path, edge: int=THUMBNAIL_EDGE, copy_to: Path \| None=None)` | 构造源 PDF 页缩略图 worker。 |
| `cancel() -> None` | 请求中止：渲染循环在下一页之前退出（关程序用，不必等整本跑完）。 |
| `wait_copy(timeout: float) -> bool` | 等复制线程收手，最多 `timeout` 秒；返回是否已结束。 |
| `run() -> None` | 并行复制 + 逐页渲染缩略图；任务目录被删时中止并报 failed。 |

##### `__init__(pdf_path: Path, out_dir: Path, edge: int=THUMBNAIL_EDGE, copy_to: Path | None=None)`

构造源 PDF 页缩略图 worker。

pdf_path 为源文件；out_dir 为 thumbnails/source/；edge 最长边
（默认 256）。缩略图命名 {page+1:04d}.jpg，与预览缓存一致。

copy_to 给了就**另起一个线程**把它复制成任务目录里的源文件副本
（原子落地）；缩略图不等它——先用源文件渲首批，副本落地后剩下的页
再从副本渲。源文件随后被移动/删除都不影响已落地的副本。

##### `wait_copy(timeout: float) -> bool`

等复制线程收手，最多 `timeout` 秒；返回是否已结束。

⚠️ 为什么需要（2026-09-26 审计）：复制是在**独立 daemon 线程**里做的，
`cancel()` 只置渲染循环的中止标志，打不断正在写的复制。而复制中的
`.part` 文件是**打开的句柄**——删任务时 `rmtree` 会一直
`PermissionError`（Windows）。所以删任务前必须给复制一个收手的机会。

##### `run() -> None`

装饰器：`Slot()`

并行复制 + 逐页渲染缩略图；任务目录被删时中止并报 failed。

⚠️ **顺序：缩略图一秒都不等复制**。复制丢进独立线程，缩略图立刻从
**源文件**开渲、首批（一屏）先出；页间只顺路看一眼复制好了没
（`is_alive()`，**不 join**），好了就换成从副本继续——源文件之后被
挪走/删掉也不影响剩下的页。慢盘上复制 700MB 要几十秒，任何"等它"
都会把整本缩略图停住，用户看到的就是"导入是串行的"。

⚠️ **每页先查缓存**：命名与预览查看器的缓存一致（``0001.jpg``），
已存在且不比源 PDF 旧的直接跳过。否则重复导入同一份 PDF（或把任务
目录复制过来）时，80 页的书要白渲染 80 页——用户看到的正是「明明
已经有缩略图了还在重新生成」。

---

## `desktop.workers.task_rows_worker`

源码：[`desktop/workers/task_rows_worker.py`](../../desktop/workers/task_rows_worker.py)

任务列表行的读取（后台线程）。

列表页刷新要遍历全部任务、逐个读它的 ``runs.json`` 才能拿到四个阶段的状态。
任务一多、或单个任务的 runs 记录一多，这串读盘就会把 **UI 线程**占住——窗口
明明已经画出来了，内容却要再等一截才出现。

放到这里在后台线程读，读完一次性把整批行回传主线程渲染。只读不写，因此
与主线程的 store 访问不冲突。

⚠️ **每个任务的节点数量不是固定的**（用户 2026-10-03 口径："任务列表节点
到底有几个需要根据详情决定"）：胶囊**按本任务自己的流程图**给——图上有几步
就有几枚，图上删掉的步骤不显示。叠加一条用户 2026-10-05 的口径：「图片拼版」
要在**图里**且在详情里勾了「在流程中启用图片拼版」才进流程，此时「PDF」前面
多一个「拼版」胶囊；没勾的、或流程图里没有这一格的，都不占节点。两处判据
必须同源：
- **插不插 / 详情里流程走不走** → ``store.imposition_enabled()``（只看勾没勾，
  与 ``ImpositionMixin.imposition_active`` 同一口径）；
- **胶囊的颜色** → 再叠一层"有没有拼版页"（绿=已能出图，灰=还没拼版）。
拼版没有 runs.json 记录（它是纯合成、不走 worker），所以状态只能这么派生。

⚠️⚠️ **颜色必须按"节点"取，不能按"阶段"取**（2026-11-17 用户报 0011）：
「检测版框」这一格在 ``runs.json`` 里对应**两个动作**——``detect``（YOLO
出框）与 ``detect_submit``（提交裁图）。用户手工标注 / 沿用上一页时只跑
后者，``runs["detect"]`` 压根没有记录；按阶段取就会显示灰色「未执行」，
可它的产物（裁好的图）明明已经产出、下游去底/拼版/PDF 全跑完了。
用户口径：「只要这个节点执行过，那么就应当是生效的」。
判据与详情页步骤条**同一口径**（``TaskDetailPage._slot_state``）：
``store.node_states()`` 按**节点 id** 归并同格内的全部动作，谁跑过都算这一格
跑过。别在这里按 ``stage`` 取 ``stage_states()``——那会把同格的动作拆开看。

### `class TaskRowsWorker(QObject)`

读全量任务行（只读，不落任何盘）。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(store) -> None` | store 只用于读（list_tasks / stage_states / imposition_enabled），不写。 |
| `run() -> None` | 遍历任务生成摘要行；异常回传 failed，不抛到线程外。 |

---

## `desktop.workers.thumb_cache_worker`

源码：[`desktop/workers/thumb_cache_worker.py`](../../desktop/workers/thumb_cache_worker.py)

**独立任务左栏缩略图的统一缓存层**（``~/Documents/gujitools/singletask/<独立功能>/``）。

用户 2026-10-03 的要求之一是「**所有独立任务左侧显示的都是缩略图**」。此前
只有图片提取页有 PDF 页缩略图（走 ``PdfViewerWidget`` 自己的缩略图通道），
其余四页左栏塞的是**原图**或各自的专用预览控件——同一件「看一批图」的事在五个
页面有五种实现，缓存也无处安放。

本模块管**非 PDF 源**（一批图片）这一半：把每张图渲成
``singletask/<独立功能>/thumbs/<边长>/<键>.jpg``（路径规则见
:func:`desktop.utils.files.image_thumb_cache_path`）。

PDF 源**不在这里**——它已有了一份成熟实现（``PreviewWorker`` 的缩略图通道：
单飞锁、按耗时让出 GIL、原子写、命中缓存直接读、页边界可取消），再写一份必然
漂移，而且那份代码里每条注释都在解释踩过的坑。PDF 侧由
:class:`~desktop.components.viewers.pdf_page_source.PdfPageSource` 直接驱动
那个通道。

⚠️ 本模块只写**缓存**，不碰产物：模块页的输出目录仍由
:meth:`desktop.steps.spec.StepSpec.default_output` 决定（用户明确要求「生成
目录按照原先的」）。

⚠️ **透明 = 白底**（用户 2026-10-04「拼版左列缩略图全是黑的」）：去底色
（rembg）产物是**调色板 PNG、白底被标记为透明**（``tRNS``）。Qt 解码为
``ARGB32_Premultiplied``（透明像素 RGB=0），而缓存是 **JPEG——没有 alpha
通道**：直接编码时"透明 = 黑"会被**固化**成纯黑图（用户看到的黑块就是它）。
所以本模块产出前一律过 :func:`flatten_on_white`（白纸黑字，与打印/合成
效果一致）；修复前写坏的历史全黑缓存由 :func:`is_all_black` 兜底重渲自愈。

### 模块常量

| 名称 | 值 |
| --- | --- |
| MIN_THUMB_BYTES | `512` |

### `class ImageThumbCacheWorker(QObject)`

把一批**源图片**的缩略图渲进 singletask 缓存，逐张就绪即发一次。

信号口径与既有的 ``ImageListWorker`` 一致（``thumbnail_ready(int, QImage,
str)`` / ``completed`` / ``failed``），所以各查看器的分批装载
(:class:`~desktop.components.viewers.thumbs_loader.ThumbsMixin`) 能原样复用
——只是这里第三参数是**缓存文件路径**而不是源图路径（缓存写完前它可能是
空串：那一张仍然会显示，只是不承诺下次命中）。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(paths: list[Path \| str], out_dir: Path \| str, edge: int=THUMBNAIL_EDGE, names: list[str \| None] \| None=None)` | ``paths`` 为源图清单；``out_dir`` 是这一批共用的缓存目录 |
| `cancel() -> None` | 请求中止：在**下一张**之前退出（已写好的都在盘上，重进直接命中）。 |
| `cache_path(index: int) -> Path` | 第 index 张图的缓存路径（宿主拿去当 ``thumb_provider`` 的答案）。 |
| `run() -> None` | 逐张：命中缓存直接读，否则渲一张并原子写盘。 |

##### `__init__(paths: list[Path | str], out_dir: Path | str, edge: int=THUMBNAIL_EDGE, names: list[str | None] | None=None)`

``paths`` 为源图清单；``out_dir`` 是这一批共用的缓存目录
（``singletask/<独立功能>/thumbs/<边长>/``）；``edge`` 为缩略图最长边。

``names``（可选，与 ``paths`` 等长）：每张图**显式指定的缓存文件名**。
给了就用它，为 ``None`` 的项回落到 :func:`thumb_cache_file` 的图键命名。

⚠️ 什么时候需要它（用户 2026-10-04「只保留一份、按序号处理」）：extract
的缓存文件名是**序号**（``0001.jpg``），与源图文件名无关——同一页的缩略图
在「未提取」阶段是 PDF 渲染、「提取后」是产物重渲，两次都写**同一个文件**。
这时目标名只能由调用方按序号给出，不能从路径反推。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `thumb_cache_file(out_dir: Path \| str, image: Path \| str) -> Path` | 一张源图在 ``out_dir`` 下的缓存文件名（去后缀 + 大小 + 路径指纹）。 |
| `stat_mtime(path) -> float` | 文件 mtime；取不到返回 0（拿不到就当"缓存都是新的"→ 不重渲）。 |
| `cache_usable(target: Path, source_mtime: float) -> bool` | 缓存缩略图能不能用：不比源图旧，且体积不像截断。 |
| `is_all_black(image: QImage) -> bool` | 整张图是否**纯黑**（历史坏缓存的"体检"，见 :func:`flatten_on_white`）。 |
| `decode_sized(path: Path, edge: int) -> QImage` | 按最长边 ``edge`` 缩放解码一张图（尽量不把整张原图读进内存）。 |
| `flatten_on_white(image: QImage) -> QImage` | 把**带 alpha 的图**合成到白底；无 alpha（或空图）原样返回。 |
| `encode_jpeg(image: QImage, quality: int=80) -> bytes` | QImage → JPEG 字节。 |

#### `thumb_cache_file(out_dir: Path | str, image: Path | str) -> Path`

一张源图在 ``out_dir`` 下的缓存文件名（去后缀 + 大小 + 路径指纹）。

⚠️ 键**必须逐图算**、不能按序号：图片源的条目名五花八门（``1.jpg`` /
``右-01.png``…），按序号命名一旦清单顺序变了就会张冠李戴——拿到的是
**别张图的缓存**。这与 PDF 侧「按页号命名 ⇒ 必须按书分目录」是同一个坑。

#### `is_all_black(image: QImage) -> bool`

整张图是否**纯黑**（历史坏缓存的"体检"，见 :func:`flatten_on_white`）。

修复透明压黑之前写下的缓存是全黑 JPEG，而 :func:`cache_usable` 只看
mtime/体积——这些坏缓存 mtime 比源图新（写完之后源图没再动过），会被
**永久命中**。读缓存时做一次纯黑体检，命中就删掉重渲，坏缓存自愈。

⚠️ 判据是**精确纯黑**：整张 JPEG 的 DCT 系数全为 0 时解码回来精确为
(0,0,0)，实测成立；有内容的图绝不会落入此判据。极端的"源图本就是一
张全黑页"会被每次重渲一遍（毫秒级），代价可忽略、换来的是坏缓存绝不
会永久钉在界面上。

#### `decode_sized(path: Path, edge: int) -> QImage`

按最长边 ``edge`` 缩放解码一张图（尽量不把整张原图读进内存）。

与 :class:`~desktop.workers.image_list_worker.ImageListWorker` 同一套做法：
``QImageReader.setScaledSize`` 让解码器直接出目标尺寸；少数格式/异常文件
缩放解码会失败，回退到整图解码后内存缩放。

#### `flatten_on_white(image: QImage) -> QImage`

把**带 alpha 的图**合成到白底；无 alpha（或空图）原样返回。

⚠️ 为什么必须有这一步（用户 2026-10-04「拼版左列全是黑的」实锤往
事）：去底色产物是"**白底被标记为透明**"的调色板 PNG。Qt 解码成
``ARGB32_Premultiplied``——透明像素的 RGB 是 0；而缓存的 JPEG 没有
alpha 通道，**直接编码 = 把透明固化成黑色**，于是整张缩略图纯黑
（实测：一张 256px 的坏缓存只有 1331 字节、全图 (0,0,0)）。

这类图"透明"的语义就是**纸色（白）**，合成到白底是唯一正确读法：
白纸黑字，与打印/合成后的效果一致。不给 alpha 的图（照片、扫描图）
原样直通，零改动成本。

#### `encode_jpeg(image: QImage, quality: int=80) -> bytes`

QImage → JPEG 字节。

⚠️ ``QImage.save`` 只能写**文件**，这里借 ``QBuffer`` 拿字节——因为落盘
必须走 :func:`utils.file_utils.write_bytes_atomic`（非原子写留下的截断
JPEG，mtime 也是新的，会被上面的 :func:`cache_usable` 永久当成有效缓存
且没有任何自愈路径）。

---

## `desktop.workers.update_worker`

源码：[`desktop/workers/update_worker.py`](../../desktop/workers/update_worker.py)

「检查更新」的网络 worker（后台线程 + **多线路测速**查 GitHub Release 最新版）。

为什么在子线程
--------------
点「帮助 → 检查更新」要打网络（可能还要并发测 4 条线路），在主线程做就是"点了菜单、
界面卡住"——与本项目「重活/网络全走 worker」的口径一致（见 ``worker_host``）。

为什么要**镜像/测速**（用户 2026-10-15）
---------------------------------------
「github 容易被 ban，所以可以使用代理」——同一个 API 地址可以拼上加速前缀再访问：

    https://v6.gh-proxy.org/  +  https://api.github.com/repos/.../releases/latest
    https://v4.gh-proxy.org/  +  ...
    https://cdn.gh-proxy.org/ +  ...

于是共四种方案（**直连 + 三个镜像**，见 :data:`MIRROR_PREFIXES`）。**先测速再选最快
的那条**去取数据：四条**并发**各打一次（每条都有独立超时，互不拖累），全部失败才
报错。实测这台机器：v6 0.38s / cdn 0.44s / v4 0.69s / 直连 2.42s。

⚠️ **只镜像 API 与 release 资产（安装包/绿色版压缩包）**：实测三个镜像对
``https://github.com/<repo>/releases/latest`` 这种网页一律 **403**，而对 ``api.github.com``
与 ``/releases/download/...`` 资产都正常。所以下载地址取**资产**的
``browser_download_url`` 再拼镜像前缀，不拿网页地址。

下哪个资产：**按本机形态挑**（用户 2026-12-01）
--------------------------------------------
Windows 安装版挑 ``.exe``、Windows 绿色版挑 ``portable_*.zip``、Linux 绿色版挑
``portable_*.tar.gz``、deb 装的挑 ``.deb``——规则见 ``utils/release_target.py``
（``UpdateTarget.matches`` / ``select_asset``）。worker 把判定出的形态一并放进
返回值（``target``），界面**照它**渲染文案与收尾动作，不自己重判。

只取**原始字段**，不做判断
--------------------------
worker 只"把 release 拉下来 + 归类错误 + 给出测速排名"，**不比较版本**：比较是纯
规则（``utils.version``），放在主线程做——于是自测能只替换本文件的一个模块级函数就
覆盖"已是最新 / 有新版本 / 查询失败"三分支。

``kind`` 的词表（与 ``desktop/ui/menu.py`` 的文案表一一对应）：

===============  ==================================================
``network``      连不上（断网、四个地址全不可达）
``not_found``    HTTP 404（仓库没有 release，或仓库名变了）
``rate_limited`` HTTP 403 / 429（限流；⚠️ 镜像对**网页**返回 403 也归这里）
``bad_json``     响应不是合法 JSON / 缺 ``tag_name``
``http:<code>``  其余 HTTP 错误码，原样带出来
===============  ==================================================

### 模块常量

| 名称 | 值 |
| --- | --- |
| RELEASE_API | `"https://api.github.com/repos/zunkun/gujitools/releases/la…"` |
| TIMEOUT_SECONDS | `6.0` |
| DOWNLOAD_TIMEOUT | `300.0` |

### `class UpdateCheckError(Exception)`

检查更新失败，``kind`` 是上面词表里的分类串（界面据此选文案）。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(kind: str)` | — |

### `class UpdateCheckWorker(QObject)`

子线程里跑一次 :func:`fetch_latest_release`（QObject，运行于子线程）。

成功发 ``checked(dict)``（release 原始字段 + 线路信息），失败发 ``failed(kind)``。
⚠️ ``run()`` 整体 try/except：异常逃出子线程会让线程静默死掉、界面永远停在
"正在检查"（仓库硬规则）。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(url: str=RELEASE_API, timeout: float=TIMEOUT_SECONDS)` | — |
| `run() -> None` | 执行一次检查并通过信号回报结果（异常一律走 ``failed``）。 |

### `class AppDownloadWorker(QObject)`

子线程里把**安装包**下下来（应用内下载；用户 2026-10-16 要求）。

与 :class:`~desktop.workers.data_package_worker.DataDownloadWorker` 共用
``utils.download.stream_to_file``；差别是这里**不做替换/重载**——安装包只是
下到用户目录，真正的安装交给安装器（见 ``desktop/ui/menu.py`` 的
``_install_and_restart``）。

信号：``progress(int)`` / ``stage(str)`` / ``finished(dict)`` / ``failed(str)``。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `__init__(url: str, dest, sha256: str='', size: int=0, timeout: float=DOWNLOAD_TIMEOUT)` | — |
| `cancel() -> None` | 请求取消（``WorkerHost.shutdown_workers`` 也会调它）。 |
| `run() -> None` | 下载安装包并通过信号回报结果（异常一律走 ``failed``）。 |

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `pick_asset(payload: dict, target: UpdateTarget \| None=None) -> dict` | release 里**与本机形态匹配**的发布资产；挑不到时返回 ``{}``。 |
| `probe_mirrors(url: str=RELEASE_API, timeout: float=TIMEOUT_SECONDS, target: UpdateTarget \| None=None) -> list[dict]` | **并发**测四条线路，返回按耗时升序的排名（每条：前缀/标签/是否可用/耗时/下载地址）。 |
| `fetch_latest_release(url: str=RELEASE_API, timeout: float=TIMEOUT_SECONDS, target: UpdateTarget \| None=None) -> dict` | 经**最快线路**拉取最新 release；四条全败抛 :class:`UpdateCheckError`。 |

#### `pick_asset(payload: dict, target: UpdateTarget | None=None) -> dict`

release 里**与本机形态匹配**的发布资产；挑不到时返回 ``{}``。

规则全在 ``utils/release_target.select_asset``（用户 2026-12-01）：

- Windows 安装版 → ``gujitools_setup_*.exe``；
- Windows 绿色版 → ``gujitools_portable_*_windows-*.zip``；
- Linux 绿色版 → ``gujitools_portable_*_linux-*.tar.gz``；
- Linux deb 版 → ``gujitools_<版本>_<架构>.deb``（架构要一致）。

⚠️ **不再"优先 .exe、其次第一个资产"**（老口径）：那条兜底会 Linux 挑到 exe、
绿色版用户挑到安装包。现在挑不到就是挑不到，界面改走「前往下载页」。

返回 ``{"name", "url", "size", "sha256", "form", "platform"}``；``sha256`` 取
GitHub API 资产对象的 ``digest``（形如 ``"sha256:..."``），**老 release 没有
这个字段** ⇒ 空串，此时下载后不做校验（不谎报"校验失败"）。

#### `probe_mirrors(url: str=RELEASE_API, timeout: float=TIMEOUT_SECONDS, target: UpdateTarget | None=None) -> list[dict]`

**并发**测四条线路，返回按耗时升序的排名（每条：前缀/标签/是否可用/耗时/下载地址）。

⚠️ 并发是必须的：串行等四条，最坏 4×超时，用户点一下要瞪 24 秒。
⚠️ 排名里**带**``download_url``（用它自己的前缀拼出来的**本形态**资产地址）——
界面的「换条线路」直接取用，不必再回头拼一次（也就不会漏同步拼接规则）。
⚠️ 没有匹配本形态的资产时 ``download_url`` 是空串（**不**退回 .exe）：
界面见到没有可下地址就改走「前往下载页」，而不是给个装不上的包。

一条都没通时**不抛异常**，由 :func:`fetch_latest_release` 依据排名归类报错
（这样"哪几条怎么了"对界面也拿得到）。

#### `fetch_latest_release(url: str=RELEASE_API, timeout: float=TIMEOUT_SECONDS, target: UpdateTarget | None=None) -> dict`

经**最快线路**拉取最新 release；四条全败抛 :class:`UpdateCheckError`。

⚠️ 刻意做成**模块级函数**（而不是 worker 的方法）：自测要能整体替换它，从而不碰
真网络地覆盖成功/失败路径。所以它保留 ``(url, timeout)`` 的前两个位置参数
——worker 只按这两个调用，``target`` 由默认值在本机判定。

返回 ``{"tag_name", "html_url", "name", "published_at", "prerelease", "assets"}``
再加这几样界面要用的东西：

- ``asset``：**与本机形态匹配**的资产（可能为 ``{}``，见 :func:`pick_asset`）；
- ``target``：本次判定出的形态（``form`` / ``platform`` / ``arch`` / ``label``），
  界面**照它**渲染文案与收尾动作，不自己重判；
- ``mirror_prefix`` / ``mirror_label``：这次用的是哪条线路（直连为空串/"直连"）；
- ``download_url``：**拼过该线路前缀**的资产下载地址（没有匹配资产时为空串）；
- ``ranking``：四条线路的测速排名（含每条的 ``download_url``，供"换条线路"）。

---

## `desktop.workers.worker_host`

源码：[`desktop/workers/worker_host.py`](../../desktop/workers/worker_host.py)

WorkerHost：在拥有者 widget 内启动一次性后台 worker 线程并自动回收。

### 模块常量

| 名称 | 值 |
| --- | --- |
| _DETACHED_THREADS | `[]` |

### `class WorkerHost`

Mixin：在拥有者 widget 内启动一次性后台 worker 线程。

#### 方法

| 方法 | 说明 |
| --- | --- |
| `run_worker(factory, wire) -> None` | 启动一次性 worker 线程并登记引用以便回收。 |
| `shutdown_workers(wait_ms: int \| None=None) -> None` | 退出并等待所有后台线程，随后清空引用表。 |

##### `run_worker(factory, wire) -> None`

启动一次性 worker 线程并登记引用以便回收。

factory() 负责造 worker，wire(worker, thread) 负责连信号；线程结束后
worker **与 QThread 对象本身**都回收，避免长会话下线程对象堆积。

⚠️⚠️ **必须回收 QThread 本身**（2026-11-21 实测「内存越用越大」）：
它的 parent 是本宿主（长寿命的 viewer / 详情页），只从 ``_threads``
里移除**不会**析构 C++ 对象——parent 仍持有它。于是每翻一页、每批
缩略图就永久留下一个 QThread（实测约 0.25MB/次），一本千页书滚一遍
就是几百 MB，返回列表也不回落。

##### `shutdown_workers(wait_ms: int | None=None) -> None`

退出并等待所有后台线程，随后清空引用表。

``wait_ms``：等待上限（毫秒）；传 ``0`` = **不等**，把线程摘出去让它
自然跑完（关窗这类绝不能让 GUI 卡住的路径用，见
:meth:`ImageZoomDialog.closeEvent`）。不传沿用 ``SHUTDOWN_WAIT_MS``。

先给每个 worker 发一次 `cancel()`（有的话）——批量缩略图那种长循环
只有收到中止信号才会在页边界退出（见 `PreviewWorker.cancel`），
不然 `wait` 注定超时、线程被摘出去后还在后台啃 GIL。
等不到的线程交给 `stop_thread` 摘出父对象（否则 QThread 在运行中被销毁
会让 Qt abort —— 见 `stop_thread` 的说明）。

### 模块函数

| 函数 | 说明 |
| --- | --- |
| `connect_queued(owner, signal, slot, thread=None) -> QObject` | worker 信号 → 主线程闭包的**唯一正确写法**，返回中继对象。 |
| `wait_detached(timeout_ms: int=3000) -> list[QThread]` | 等被摘出的线程自然跑完，最多 ``timeout_ms``；返回**仍在跑**的那些。 |
| `stop_thread(thread: QThread, timeout_ms: int, label: str) -> bool` | 请线程收手并最多等 `timeout_ms`；等不到就**摘下来别让它被销毁**。 |

#### `connect_queued(owner, signal, slot, thread=None) -> QObject`

worker 信号 → 主线程闭包的**唯一正确写法**，返回中继对象。

⚠️ 直接 ``signal.connect(lambda ...)`` 会让闭包在 **worker 线程**执行。
里面一旦碰 widget（``strip.set_item_icon``、``view.clear_image``、
``set_image``…），Qt 内部就在子线程启动定时器，控制台刷屏
``QBasicTimer::start: Timers cannot be started from another thread``
（每张缩略图一条——用户报告的就是这个）。连到**宿主 QObject 的绑定
方法**（``worker.finished.connect(self._ready)``）本来就安全，无需本
助手；闭包 / lambda 一律走这里。

owner 为宿主 widget（主线程），thread 给了就在线程结束时回收中继，
避免长会话反复加载累积出一批中继对象。

#### `wait_detached(timeout_ms: int=3000) -> list[QThread]`

等被摘出的线程自然跑完，最多 ``timeout_ms``；返回**仍在跑**的那些。

退出路径专用（:func:`desktop.app.main`）：摘出的线程事后可能自己跑完，
但若进程先走到解释器收尾，module 引用被清空 ⇒ QThread 运行中被析构 ⇒
Qt abort（``QThread: Destroyed while thread is still running``，用户看到
的就是"关程序时崩一下"）。调用方据返回值决定是否硬退（``os._exit``），
等价于"不拆还有活干的线程，直接让进程结束"。

#### `stop_thread(thread: QThread, timeout_ms: int, label: str) -> bool`

请线程收手并最多等 `timeout_ms`；等不到就**摘下来别让它被销毁**。

返回 True 表示已结束。

为什么不能只 `quit()+wait()+丢引用`（2026-09-26 审计）
    `quit()` 只结束线程的事件循环，打不断正在执行的槽。本项目里
    `PreviewWorker._render_all_thumbnails`（整本缩略图）与 `PreviewWorker`
    的单页渲染都是长阻塞循环，`HashWorker` 要算完整本 PDF 的 SHA-256
    （800MB 约 1~2s）。这些线程都 parent 在 widget 上，而项目的退出路径是
    「worker 线程仍在跑时先销毁 widget」→ QThread 对象被销毁 → Qt abort
    （用户看到的是"关程序时崩一下"）。等不到时的正确做法不是假装成功，
    而是把线程从父对象上摘下来、由模块级列表持有引用，让它自然跑完。

---
