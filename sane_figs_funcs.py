"""مولّد تلقائياً — مكتبة sane_figs لـ APL.

مكتبة sane_figs للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sane_figs، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SANE_FIGS_FUNCS = {
    "سان_فيجس_إنشاء_عينة_بريسيت_يامل": "sane_figs.create_sample_preset_yaml",
    "سان_فيجس_إنشاء_عينة_كولوروي_يامل": "sane_figs.create_sample_colorway_yaml",
    "سان_فيجس_ادابتيرس_أساس_أساس_ادابتير": "sane_figs.adapters.base.BaseAdapter",
    "سان_فيجس_ادابتيرس_أساس_أساس_ادابتير_أضف_واتيرمارك": "sane_figs.adapters.base.BaseAdapter.add_watermark",
    "سان_فيجس_ادابتيرس_أساس_أساس_ادابتير_ابلي_ستيل": "sane_figs.adapters.base.BaseAdapter.apply_style",
    "سان_فيجس_ادابتيرس_أساس_أساس_ادابتير_ابلي_كولوروي": "sane_figs.adapters.base.BaseAdapter.apply_colorway",
    "سان_فيجس_ادابتيرس_أساس_أساس_ادابتير_جلب_فيرسيون": "sane_figs.adapters.base.BaseAdapter.get_version",
    "سان_فيجس_ادابتيرس_أساس_أساس_ادابتير_جلب_فيرسيون_صف": "sane_figs.adapters.base.BaseAdapter.get_version_tuple",
    "سان_فيجس_ادابتيرس_أساس_أساس_ادابتير_جلب_وريجينال_سيتينجس": "sane_figs.adapters.base.BaseAdapter.get_original_settings",
    "سان_فيجس_ادابتيرس_أساس_أساس_ادابتير_ريسيت_ستيل": "sane_figs.adapters.base.BaseAdapter.reset_style",
    "سان_فيجس_ادابتيرس_أساس_أساس_ادابتير_ساف_وريجينال_سيتينجس": "sane_figs.adapters.base.BaseAdapter.save_original_settings",
    "سان_فيجس_ادابتيرس_أساس_أساس_ادابتير_هل_افيلابل": "sane_figs.adapters.base.BaseAdapter.is_available",
    "سان_فيجس_ادابتيرس_التير_التير_ادابتير": "sane_figs.adapters.altair.AltairAdapter",
    "سان_فيجس_ادابتيرس_التير_التير_ادابتير_أضف_واتيرمارك": "sane_figs.adapters.altair.AltairAdapter.add_watermark",
    "سان_فيجس_ادابتيرس_التير_التير_ادابتير_ابلي_اكسيس_تيتل_سباسينج": "sane_figs.adapters.altair.AltairAdapter.apply_axis_title_spacing",
    "سان_فيجس_ادابتيرس_التير_التير_ادابتير_ابلي_تيتل_إعداد": "sane_figs.adapters.altair.AltairAdapter.apply_title_config",
    "سان_فيجس_ادابتيرس_التير_التير_ادابتير_ابلي_ستيل": "sane_figs.adapters.altair.AltairAdapter.apply_style",
    "سان_فيجس_ادابتيرس_التير_التير_ادابتير_ابلي_كولوروي": "sane_figs.adapters.altair.AltairAdapter.apply_colorway",
    "سان_فيجس_ادابتيرس_التير_التير_ادابتير_ابلي_ليجيند_إعداد": "sane_figs.adapters.altair.AltairAdapter.apply_legend_config",
    "سان_فيجس_ادابتيرس_التير_التير_ادابتير_جلب_فيرسيون": "sane_figs.adapters.altair.AltairAdapter.get_version",
    "سان_فيجس_ادابتيرس_التير_التير_ادابتير_ريسيت_ستيل": "sane_figs.adapters.altair.AltairAdapter.reset_style",
    "سان_فيجس_ادابتيرس_التير_التير_ادابتير_هل_افيلابل": "sane_figs.adapters.altair.AltairAdapter.is_available",
    "سان_فيجس_ادابتيرس_بلوتلي_بلوتلي_ادابتير": "sane_figs.adapters.plotly.PlotlyAdapter",
    "سان_فيجس_ادابتيرس_بلوتلي_بلوتلي_ادابتير_أضف_واتيرمارك": "sane_figs.adapters.plotly.PlotlyAdapter.add_watermark",
    "سان_فيجس_ادابتيرس_بلوتلي_بلوتلي_ادابتير_ابلي_اكسيس_تيتل_سباسينج": "sane_figs.adapters.plotly.PlotlyAdapter.apply_axis_title_spacing",
    "سان_فيجس_ادابتيرس_بلوتلي_بلوتلي_ادابتير_ابلي_تيتل_إعداد": "sane_figs.adapters.plotly.PlotlyAdapter.apply_title_config",
    "سان_فيجس_ادابتيرس_بلوتلي_بلوتلي_ادابتير_ابلي_ستيل": "sane_figs.adapters.plotly.PlotlyAdapter.apply_style",
    "سان_فيجس_ادابتيرس_بلوتلي_بلوتلي_ادابتير_ابلي_كولوروي": "sane_figs.adapters.plotly.PlotlyAdapter.apply_colorway",
    "سان_فيجس_ادابتيرس_بلوتلي_بلوتلي_ادابتير_ابلي_ليجيند_إعداد": "sane_figs.adapters.plotly.PlotlyAdapter.apply_legend_config",
    "سان_فيجس_ادابتيرس_بلوتلي_بلوتلي_ادابتير_جلب_فيرسيون": "sane_figs.adapters.plotly.PlotlyAdapter.get_version",
    "سان_فيجس_ادابتيرس_بلوتلي_بلوتلي_ادابتير_ريسيت_ستيل": "sane_figs.adapters.plotly.PlotlyAdapter.reset_style",
    "سان_فيجس_ادابتيرس_بلوتلي_بلوتلي_ادابتير_هل_افيلابل": "sane_figs.adapters.plotly.PlotlyAdapter.is_available",
    "سان_فيجس_ادابتيرس_سيبورن_سيبورن_ادابتير": "sane_figs.adapters.seaborn.SeabornAdapter",
    "سان_فيجس_ادابتيرس_سيبورن_سيبورن_ادابتير_أضف_واتيرمارك": "sane_figs.adapters.seaborn.SeabornAdapter.add_watermark",
    "سان_فيجس_ادابتيرس_سيبورن_سيبورن_ادابتير_ابلي_اكسيس_تيتل_سباسينج": "sane_figs.adapters.seaborn.SeabornAdapter.apply_axis_title_spacing",
    "سان_فيجس_ادابتيرس_سيبورن_سيبورن_ادابتير_ابلي_تيتل_إعداد": "sane_figs.adapters.seaborn.SeabornAdapter.apply_title_config",
    "سان_فيجس_ادابتيرس_سيبورن_سيبورن_ادابتير_ابلي_ستيل": "sane_figs.adapters.seaborn.SeabornAdapter.apply_style",
    "سان_فيجس_ادابتيرس_سيبورن_سيبورن_ادابتير_ابلي_كولوروي": "sane_figs.adapters.seaborn.SeabornAdapter.apply_colorway",
    "سان_فيجس_ادابتيرس_سيبورن_سيبورن_ادابتير_ابلي_ليجيند_إعداد": "sane_figs.adapters.seaborn.SeabornAdapter.apply_legend_config",
    "سان_فيجس_ادابتيرس_سيبورن_سيبورن_ادابتير_جلب_فيرسيون": "sane_figs.adapters.seaborn.SeabornAdapter.get_version",
    "سان_فيجس_ادابتيرس_سيبورن_سيبورن_ادابتير_ريسيت_ستيل": "sane_figs.adapters.seaborn.SeabornAdapter.reset_style",
    "سان_فيجس_ادابتيرس_سيبورن_سيبورن_ادابتير_هل_افيلابل": "sane_figs.adapters.seaborn.SeabornAdapter.is_available",
    "سان_فيجس_ادابتيرس_ماتبلوتليب_ماتبلوتليب_ادابتير": "sane_figs.adapters.matplotlib.MatplotlibAdapter",
    "سان_فيجس_ادابتيرس_ماتبلوتليب_ماتبلوتليب_ادابتير_أضف_واتيرمارك": "sane_figs.adapters.matplotlib.MatplotlibAdapter.add_watermark",
    "سان_فيجس_ادابتيرس_ماتبلوتليب_ماتبلوتليب_ادابتير_ابلي_اكسيس_تيتل_سباسينج": "sane_figs.adapters.matplotlib.MatplotlibAdapter.apply_axis_title_spacing",
    "سان_فيجس_ادابتيرس_ماتبلوتليب_ماتبلوتليب_ادابتير_ابلي_تيتل_إعداد": "sane_figs.adapters.matplotlib.MatplotlibAdapter.apply_title_config",
    "سان_فيجس_ادابتيرس_ماتبلوتليب_ماتبلوتليب_ادابتير_ابلي_ستيل": "sane_figs.adapters.matplotlib.MatplotlibAdapter.apply_style",
    "سان_فيجس_ادابتيرس_ماتبلوتليب_ماتبلوتليب_ادابتير_ابلي_كولوروي": "sane_figs.adapters.matplotlib.MatplotlibAdapter.apply_colorway",
    "سان_فيجس_ادابتيرس_ماتبلوتليب_ماتبلوتليب_ادابتير_ابلي_ليجيند_إعداد": "sane_figs.adapters.matplotlib.MatplotlibAdapter.apply_legend_config",
    "سان_فيجس_ادابتيرس_ماتبلوتليب_ماتبلوتليب_ادابتير_جلب_فيرسيون": "sane_figs.adapters.matplotlib.MatplotlibAdapter.get_version",
    "سان_فيجس_ادابتيرس_ماتبلوتليب_ماتبلوتليب_ادابتير_ريسيت_ستيل": "sane_figs.adapters.matplotlib.MatplotlibAdapter.reset_style",
    "سان_فيجس_ادابتيرس_ماتبلوتليب_ماتبلوتليب_ادابتير_هل_افيلابل": "sane_figs.adapters.matplotlib.MatplotlibAdapter.is_available",
    "سان_فيجس_بوبليكاتيون_ستيل": "sane_figs.publication_style",
    "سان_فيجس_جلب_كولوروي": "sane_figs.get_colorway",
    "سان_فيجس_حمّل_كولوروي_فروم_يامل": "sane_figs.load_colorway_from_yaml",
    "سان_فيجس_حمّل_كولورويس_فروم_يامل": "sane_figs.load_colorways_from_yaml",
    "سان_فيجس_ريجيستير_كولوروي": "sane_figs.register_colorway",
    "سان_فيجس_ريسيت": "sane_figs.reset",
    "سان_فيجس_ستيلينج_كولورويس_جلب_كولوروي": "sane_figs.styling.colorways.get_colorway",
    "سان_فيجس_ستيلينج_كولورويس_ريجيستير_كولوروي": "sane_figs.styling.colorways.register_colorway",
    "سان_فيجس_ستيلينج_كولورويس_قائمة_كولورويس": "sane_figs.styling.colorways.list_colorways",
    "سان_فيجس_ستيلينج_كولورويس_كولوروي": "sane_figs.styling.colorways.Colorway",
    "سان_فيجس_ستيلينج_كولورويس_ونريجيستير_كولوروي": "sane_figs.styling.colorways.unregister_colorway",
    "سان_فيجس_ستيلينج_لياوت_اكسيس_تيتل_سباسينج_إعداد": "sane_figs.styling.layout.AxisTitleSpacingConfig",
    "سان_فيجس_ستيلينج_لياوت_بلوت_ستيل": "sane_figs.styling.layout.PlotStyle",
    "سان_فيجس_ستيلينج_لياوت_تيتل_إعداد": "sane_figs.styling.layout.TitleConfig",
    "سان_فيجس_ستيلينج_لياوت_ليجيند_إعداد": "sane_figs.styling.layout.LegendConfig",
    "سان_فيجس_ستيلينج_واتيرماركس_إنشاء_نص_واتيرمارك": "sane_figs.styling.watermarks.create_text_watermark",
    "سان_فيجس_ستيلينج_واتيرماركس_إنشاء_يماج_واتيرمارك": "sane_figs.styling.watermarks.create_image_watermark",
    "سان_فيجس_ستيلينج_واتيرماركس_جلب_واتيرمارك_بوسيتيون": "sane_figs.styling.watermarks.get_watermark_position",
    "سان_فيجس_ستيلينج_واتيرماركس_واتيرمارك_إعداد": "sane_figs.styling.watermarks.WatermarkConfig",
    "سان_فيجس_سيتوب_التير": "sane_figs.setup_altair",
    "سان_فيجس_سيتوب_بلوتلي": "sane_figs.setup_plotly",
    "سان_فيجس_سيتوب_سيبورن": "sane_figs.setup_seaborn",
    "سان_فيجس_سيتوب_ماتبلوتليب": "sane_figs.setup_matplotlib",
    "سان_فيجس_قائمة_كولورويس": "sane_figs.list_colorways",
    "سان_فيجس_كور_إعداد_ديسكوفيري_جلب_إعداد_دير": "sane_figs.core.config_discovery.get_config_dir",
    "سان_فيجس_كور_إعداد_ديسكوفيري_حمّل_كل_ديسكوفيريد_بريسيتس": "sane_figs.core.config_discovery.load_all_discovered_presets",
    "سان_فيجس_كور_إعداد_ديسكوفيري_حمّل_كل_ديسكوفيريد_كولورويس": "sane_figs.core.config_discovery.load_all_discovered_colorways",
    "سان_فيجس_كور_إعداد_ديسكوفيري_ديسكوفير_بريسيت_فيليس": "sane_figs.core.config_discovery.discover_preset_files",
    "سان_فيجس_كور_إعداد_ديسكوفيري_ديسكوفير_كولوروي_فيليس": "sane_figs.core.config_discovery.discover_colorway_files",
    "سان_فيجس_كور_إعداد_ديسكوفيري_ينسور_إعداد_دير": "sane_figs.core.config_discovery.ensure_config_dir",
    "سان_فيجس_كور_بريسيتس_بريسيت": "sane_figs.core.presets.Preset",
    "سان_فيجس_كور_بريسيتس_بريسيت_إلى_يامل_قاموس": "sane_figs.core.presets.Preset.to_yaml_dict",
    "سان_فيجس_كور_بريسيتس_بريسيت_جلب_ديسبلي_دبي": "sane_figs.core.presets.Preset.get_display_dpi",
    "سان_فيجس_كور_بريسيتس_بريسيت_فروم_نمط_اند_ستيل": "sane_figs.core.presets.Preset.from_mode_and_style",
    "سان_فيجس_كور_بريسيتس_جلب_بريسيت": "sane_figs.core.presets.get_preset",
    "سان_فيجس_كور_بريسيتس_حمّل_إعداد": "sane_figs.core.presets.load_config",
    "سان_فيجس_كور_بريسيتس_حمّل_بريسيت_فروم_ملف": "sane_figs.core.presets.load_preset_from_file",
    "سان_فيجس_كور_بريسيتس_حمّل_بريسيتس_فروم_ملف": "sane_figs.core.presets.load_presets_from_file",
    "سان_فيجس_كور_بريسيتس_ريجيستير_بريسيت": "sane_figs.core.presets.register_preset",
    "سان_فيجس_كور_بريسيتس_قائمة_بريسيتس": "sane_figs.core.presets.list_presets",
    "سان_فيجس_كور_بريسيتس_ونريجيستير_بريسيت": "sane_figs.core.presets.unregister_preset",
    "سان_فيجس_كور_ديسكوفيري_ديسكوفيري_سيرفيك": "sane_figs.core.discovery.DiscoveryService",
    "سان_فيجس_كور_ديسكوفيري_ديسكوفيري_سيرفيك_امسح_ذاكرة_مؤقتة": "sane_figs.core.discovery.DiscoveryService.clear_cache",
    "سان_فيجس_كور_ديسكوفيري_ديسكوفيري_سيرفيك_جلب_ادابتير": "sane_figs.core.discovery.DiscoveryService.get_adapter",
    "سان_فيجس_كور_ديسكوفيري_ديسكوفيري_سيرفيك_جلب_افيلابل_ليبراريس": "sane_figs.core.discovery.DiscoveryService.get_available_libraries",
    "سان_فيجس_كور_ديسكوفيري_ديسكوفيري_سيرفيك_جلب_كل_افيلابل_ادابتيرس": "sane_figs.core.discovery.DiscoveryService.get_all_available_adapters",
    "سان_فيجس_كور_ديسكوفيري_ديسكوفيري_سيرفيك_جلب_ليبراري_فيرسيون": "sane_figs.core.discovery.DiscoveryService.get_library_version",
    "سان_فيجس_كور_ديسكوفيري_ديسكوفيري_سيرفيك_جلب_ليبراري_معلومات": "sane_figs.core.discovery.DiscoveryService.get_library_info",
    "سان_فيجس_كور_ديسكوفيري_ديسكوفيري_سيرفيك_ديتيكت_ينستاليد_ليبراريس": "sane_figs.core.discovery.DiscoveryService.detect_installed_libraries",
    "سان_فيجس_كور_ديسكوفيري_ليبراري_معلومات": "sane_figs.core.discovery.LibraryInfo",
    "سان_فيجس_كور_ريجيستري_ستيل_ريجيستري": "sane_figs.core.registry.StyleRegistry",
    "سان_فيجس_كور_ريجيستري_ستيل_ريجيستري_امسح_ادابتير": "sane_figs.core.registry.StyleRegistry.clear_adapter",
    "سان_فيجس_كور_ريجيستري_ستيل_ريجيستري_امسح_كل": "sane_figs.core.registry.StyleRegistry.clear_all",
    "سان_فيجس_كور_ريجيستري_ستيل_ريجيستري_جلب_اكتيف_بريسيت": "sane_figs.core.registry.StyleRegistry.get_active_preset",
    "سان_فيجس_كور_ريجيستري_ستيل_ريجيستري_جلب_اكتيف_كولوروي": "sane_figs.core.registry.StyleRegistry.get_active_colorway",
    "سان_فيجس_كور_ريجيستري_ستيل_ريجيستري_جلب_اكتيف_واتيرمارك": "sane_figs.core.registry.StyleRegistry.get_active_watermark",
    "سان_فيجس_كور_ريجيستري_ستيل_ريجيستري_جلب_وريجينال_سيتينجس": "sane_figs.core.registry.StyleRegistry.get_original_settings",
    "سان_فيجس_كور_ريجيستري_ستيل_ريجيستري_ريجيستير_بريسيت": "sane_figs.core.registry.StyleRegistry.register_preset",
    "سان_فيجس_كور_ريجيستري_ستيل_ريجيستري_ريجيستير_كولوروي": "sane_figs.core.registry.StyleRegistry.register_colorway",
    "سان_فيجس_كور_ريجيستري_ستيل_ريجيستري_ريجيستير_واتيرمارك": "sane_figs.core.registry.StyleRegistry.register_watermark",
    "سان_فيجس_كور_ريجيستري_ستيل_ريجيستري_ساف_وريجينال_سيتينجس": "sane_figs.core.registry.StyleRegistry.save_original_settings",
    "سان_فيجس_كور_ريجيستري_ستيل_ريجيستري_قائمة_اكتيف_ادابتيرس": "sane_figs.core.registry.StyleRegistry.list_active_adapters",
    "سان_فيجس_كور_ريجيستري_ستيل_ريجيستري_يملك_اكتيف_ستيل": "sane_figs.core.registry.StyleRegistry.has_active_style",
    "سان_فيجس_كور_ستيليس_جلب_ستيل": "sane_figs.core.styles.get_style",
    "سان_فيجس_كور_ستيليس_ريجيستير_ستيل": "sane_figs.core.styles.register_style",
    "سان_فيجس_كور_ستيليس_ستيل": "sane_figs.core.styles.Style",
    "سان_فيجس_كور_ستيليس_قائمة_ستيليس": "sane_figs.core.styles.list_styles",
    "سان_فيجس_كور_ستيليس_ونريجيستير_ستيل": "sane_figs.core.styles.unregister_style",
    "سان_فيجس_كور_فاليداتيون_فاليدات_بريسيت": "sane_figs.core.validation.validate_preset",
    "سان_فيجس_كور_فاليداتيون_فاليدات_بلوت_ستيل": "sane_figs.core.validation.validate_plot_style",
    "سان_فيجس_كور_فاليداتيون_فاليدات_كولوروي": "sane_figs.core.validation.validate_colorway",
    "سان_فيجس_كور_فاليداتيون_فاليدات_واتيرمارك": "sane_figs.core.validation.validate_watermark",
    "سان_فيجس_كور_فاليداتيون_فاليداتيون_خطأ": "sane_figs.core.validation.ValidationError",
    "سان_فيجس_كور_موديس_جلب_نمط": "sane_figs.core.modes.get_mode",
    "سان_فيجس_كور_موديس_ريجيستير_نمط": "sane_figs.core.modes.register_mode",
    "سان_فيجس_كور_موديس_قائمة_موديس": "sane_figs.core.modes.list_modes",
    "سان_فيجس_كور_موديس_نمط": "sane_figs.core.modes.Mode",
    "سان_فيجس_كور_موديس_نمط_جلب_ديسبلي_دبي": "sane_figs.core.modes.Mode.get_display_dpi",
    "سان_فيجس_كور_موديس_ونريجيستير_نمط": "sane_figs.core.modes.unregister_mode",
    "سان_فيجس_كور_يامل_بارسير_YAML_بارس_خطأ": "sane_figs.core.yaml_parser.YAMLParseError",
    "سان_فيجس_كور_يامل_بارسير_YAML_فاليداتيون_خطأ": "sane_figs.core.yaml_parser.YAMLValidationError",
    "سان_فيجس_كور_يامل_بارسير_إنشاء_عينة_بريسيت_يامل": "sane_figs.core.yaml_parser.create_sample_preset_yaml",
    "سان_فيجس_كور_يامل_بارسير_إنشاء_عينة_كولوروي_يامل": "sane_figs.core.yaml_parser.create_sample_colorway_yaml",
    "سان_فيجس_كور_يامل_بارسير_حمّل_بريسيت_فروم_يامل": "sane_figs.core.yaml_parser.load_preset_from_yaml",
    "سان_فيجس_كور_يامل_بارسير_حمّل_بريسيتس_فروم_يامل": "sane_figs.core.yaml_parser.load_presets_from_yaml",
    "سان_فيجس_كور_يامل_بارسير_حمّل_ستيل_فروم_يامل": "sane_figs.core.yaml_parser.load_style_from_yaml",
    "سان_فيجس_كور_يامل_بارسير_حمّل_كولوروي_فروم_يامل": "sane_figs.core.yaml_parser.load_colorway_from_yaml",
    "سان_فيجس_كور_يامل_بارسير_حمّل_كولورويس_فروم_يامل": "sane_figs.core.yaml_parser.load_colorways_from_yaml",
    "سان_فيجس_كور_يامل_بارسير_حمّل_نمط_فروم_يامل": "sane_figs.core.yaml_parser.load_mode_from_yaml",
    "سان_فيجس_وتيلس_دبي_وتيلس_جلب_سكرين_ديمينسيونس": "sane_figs.utils.dpi_utils.get_screen_dimensions",
    "سان_فيجس_وتيلس_دبي_وتيلس_جلب_سكرين_سكال": "sane_figs.utils.dpi_utils.get_screen_scale",
    "سان_فيجس_وتيلس_دبي_وتيلس_جلب_يكسبورت_ديمينسيونس": "sane_figs.utils.dpi_utils.get_export_dimensions",
    "سان_فيجس_وتيلس_دبي_وتيلس_جلب_يكسبورت_سكال_عامل": "sane_figs.utils.dpi_utils.get_export_scale_factor",
    "سان_فيجس_وتيلس_دبي_وتيلس_ديتيكت_سكرين_دبي": "sane_figs.utils.dpi_utils.detect_screen_dpi",
    "سان_فيجس_وتيلس_فيرسيون_وتيلس_بارس_فيرسيون": "sane_figs.utils.version_utils.parse_version",
    "سان_فيجس_وتيلس_فيرسيون_وتيلس_فيرسيون_صف": "sane_figs.utils.version_utils.version_tuple",
}

SANE_FIGS_CONSTS = {
    "سان_فيجس_TYPE_تشيكينج": "sane_figs.TYPE_CHECKING",
    "سان_فيجس_ادابتيرس_أساس_TYPE_تشيكينج": "sane_figs.adapters.base.TYPE_CHECKING",
    "سان_فيجس_ادابتيرس_التير_TYPE_تشيكينج": "sane_figs.adapters.altair.TYPE_CHECKING",
    "سان_فيجس_ادابتيرس_بلوتلي_TYPE_تشيكينج": "sane_figs.adapters.plotly.TYPE_CHECKING",
    "سان_فيجس_ادابتيرس_سيبورن_TYPE_تشيكينج": "sane_figs.adapters.seaborn.TYPE_CHECKING",
    "سان_فيجس_ادابتيرس_ماتبلوتليب_TYPE_تشيكينج": "sane_figs.adapters.matplotlib.TYPE_CHECKING",
    "سان_فيجس_ستيلينج_كولورويس_TYPE_تشيكينج": "sane_figs.styling.colorways.TYPE_CHECKING",
    "سان_فيجس_ستيلينج_واتيرماركس_TYPE_تشيكينج": "sane_figs.styling.watermarks.TYPE_CHECKING",
    "سان_فيجس_كور_إعداد_ديسكوفيري_TYPE_تشيكينج": "sane_figs.core.config_discovery.TYPE_CHECKING",
    "سان_فيجس_كور_بريسيتس_TYPE_تشيكينج": "sane_figs.core.presets.TYPE_CHECKING",
    "سان_فيجس_كور_ديسكوفيري_TYPE_تشيكينج": "sane_figs.core.discovery.TYPE_CHECKING",
    "سان_فيجس_كور_ريجيستري_TYPE_تشيكينج": "sane_figs.core.registry.TYPE_CHECKING",
    "سان_فيجس_كور_ستيليس_TYPE_تشيكينج": "sane_figs.core.styles.TYPE_CHECKING",
    "سان_فيجس_كور_فاليداتيون_TYPE_تشيكينج": "sane_figs.core.validation.TYPE_CHECKING",
    "سان_فيجس_كور_موديس_TYPE_تشيكينج": "sane_figs.core.modes.TYPE_CHECKING",
    "سان_فيجس_كور_يامل_بارسير_TYPE_تشيكينج": "sane_figs.core.yaml_parser.TYPE_CHECKING",
    "سان_فيجس_وتيلس_دبي_وتيلس_TYPE_تشيكينج": "sane_figs.utils.dpi_utils.TYPE_CHECKING",
}

IMPORT_MODULES = ['sane_figs', 'sane_figs.adapters.altair', 'sane_figs.adapters.base', 'sane_figs.adapters.matplotlib', 'sane_figs.adapters.plotly', 'sane_figs.adapters.seaborn', 'sane_figs.core.config_discovery', 'sane_figs.core.discovery', 'sane_figs.core.modes', 'sane_figs.core.presets', 'sane_figs.core.registry', 'sane_figs.core.styles', 'sane_figs.core.validation', 'sane_figs.core.yaml_parser', 'sane_figs.styling.colorways', 'sane_figs.styling.layout', 'sane_figs.styling.watermarks', 'sane_figs.utils.dpi_utils', 'sane_figs.utils.version_utils']
IMPORT_CHECK = r"(?<![\w.])(?:sane_figs)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SANE_FIGS_HELP = [
    "# sane_figs - مكتبة sane_figs للغة APL",
]

_SANE_FIGS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sane_figs_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SANE_FIGS_CONSTS:
        return SANE_FIGS_CONSTS[word]
    if word in SANE_FIGS_FUNCS:
        return SANE_FIGS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SANE_FIGS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SANE_FIGS_TOKEN.sub(_sane_figs_replace, text)
