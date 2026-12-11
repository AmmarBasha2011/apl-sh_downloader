"""مولّد تلقائياً — مكتبة sh_downloader لـ APL.

مكتبة sentinelhub_downloader للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sentinelhub_downloader، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SH_DOWNLOADER_FUNCS = {
    "سينتينيلهوب_دونلودير_إعداد_إعداد": "sentinelhub_downloader.config.Config",
    "سينتينيلهوب_دونلودير_إعداد_إعداد_جلب": "sentinelhub_downloader.config.Config.get",
    "سينتينيلهوب_دونلودير_إعداد_إعداد_حمّل_إعداد": "sentinelhub_downloader.config.Config.load_config",
    "سينتينيلهوب_دونلودير_إعداد_إعداد_ساف_إعداد": "sentinelhub_downloader.config.Config.save_config",
    "سينتينيلهوب_دونلودير_إعداد_إعداد_ضبط": "sentinelhub_downloader.config.Config.set",
    "سينتينيلهوب_دونلودير_إعداد_إعداد_كونفيجور_ويزارد": "sentinelhub_downloader.config.Config.configure_wizard",
    "سينتينيلهوب_دونلودير_إعداد_إعداد_هل_كونفيجوريد": "sentinelhub_downloader.config.Config.is_configured",
    "سينتينيلهوب_دونلودير_ابي_بروسيس_بروسيس_API": "sentinelhub_downloader.api.process.ProcessAPI",
    "سينتينيلهوب_دونلودير_ابي_بروسيس_بروسيس_API_إنشاء_ديناميك_يفالسكريبت": "sentinelhub_downloader.api.process.ProcessAPI.create_dynamic_evalscript",
    "سينتينيلهوب_دونلودير_ابي_بروسيس_بروسيس_API_بروسيس_يماج": "sentinelhub_downloader.api.process.ProcessAPI.process_image",
    "سينتينيلهوب_دونلودير_ابي_بيوك_بيوكابي": "sentinelhub_downloader.api.byoc.BYOCAPI",
    "سينتينيلهوب_دونلودير_ابي_بيوك_بيوكابي_دونلود_بيوك_تيميسيريس": "sentinelhub_downloader.api.byoc.BYOCAPI.download_byoc_timeseries",
    "سينتينيلهوب_دونلودير_ابي_دونلودير_دونلودير_API": "sentinelhub_downloader.api.downloader.DownloaderAPI",
    "سينتينيلهوب_دونلودير_ابي_دونلودير_دونلودير_API_دونلود_يماج": "sentinelhub_downloader.api.downloader.DownloaderAPI.download_image",
    "سينتينيلهوب_دونلودير_ابي_سينتينيل_هوب_API": "sentinelhub_downloader.api.SentinelHubAPI",
    "سينتينيلهوب_دونلودير_ابي_سينتينيل_هوب_API_إنشاء_ديناميك_يفالسكريبت": "sentinelhub_downloader.api.SentinelHubAPI.create_dynamic_evalscript",
    "سينتينيلهوب_دونلودير_ابي_سينتينيل_هوب_API_جلب_افتراضي_يفالسكريبت": "sentinelhub_downloader.api.SentinelHubAPI.get_default_evalscript",
    "سينتينيلهوب_دونلودير_ابي_سينتينيل_هوب_API_جلب_ستاك_فيتور": "sentinelhub_downloader.api.SentinelHubAPI.get_stac_feature",
    "سينتينيلهوب_دونلودير_ابي_سينتينيل_هوب_API_جلب_ستاك_معلومات": "sentinelhub_downloader.api.SentinelHubAPI.get_stac_info",
    "سينتينيلهوب_دونلودير_ابي_سينتينيل_هوب_API_جلب_كوليكتيون_بيانات_نوع": "sentinelhub_downloader.api.SentinelHubAPI.get_collection_data_type",
    "سينتينيلهوب_دونلودير_ابي_سينتينيل_هوب_API_جلب_كوليكتيون_نوداتا_قيمة": "sentinelhub_downloader.api.SentinelHubAPI.get_collection_nodata_value",
    "سينتينيلهوب_دونلودير_ابي_سينتينيل_هوب_API_دونلود_بيوك_تيميسيريس": "sentinelhub_downloader.api.SentinelHubAPI.download_byoc_timeseries",
    "سينتينيلهوب_دونلودير_ابي_سينتينيل_هوب_API_سيرتش_يماجيس": "sentinelhub_downloader.api.SentinelHubAPI.search_images",
    "سينتينيلهوب_دونلودير_ابي_سينتينيل_هوب_API_يكستراكت_باند_معلومات": "sentinelhub_downloader.api.SentinelHubAPI.extract_band_info",
    "سينتينيلهوب_دونلودير_ابي_كاتالوج_كاتالوج_API": "sentinelhub_downloader.api.catalog.CatalogAPI",
    "سينتينيلهوب_دونلودير_ابي_كاتالوج_كاتالوج_API_جلب_افيلابل_داتيس": "sentinelhub_downloader.api.catalog.CatalogAPI.get_available_dates",
    "سينتينيلهوب_دونلودير_ابي_كاتالوج_كاتالوج_API_جلب_ستاك_فيتور": "sentinelhub_downloader.api.catalog.CatalogAPI.get_stac_feature",
    "سينتينيلهوب_دونلودير_ابي_كاتالوج_كاتالوج_API_سيرتش_يماجيس": "sentinelhub_downloader.api.catalog.CatalogAPI.search_images",
    "سينتينيلهوب_دونلودير_ابي_كلينت_سينتينيل_هوب_كلينت": "sentinelhub_downloader.api.client.SentinelHubClient",
    "سينتينيلهوب_دونلودير_ابي_كلينت_سينتينيل_هوب_كلينت_بوست": "sentinelhub_downloader.api.client.SentinelHubClient.post",
    "سينتينيلهوب_دونلودير_ابي_كلينت_سينتينيل_هوب_كلينت_جلب": "sentinelhub_downloader.api.client.SentinelHubClient.get",
    "سينتينيلهوب_دونلودير_ابي_كلينت_سينتينيل_هوب_كلينت_جلب_ش_إعداد": "sentinelhub_downloader.api.client.SentinelHubClient.get_sh_config",
    "سينتينيلهوب_دونلودير_ابي_كلينت_سينتينيل_هوب_كلينت_ريكويست_ويث_إعادة_محاولة": "sentinelhub_downloader.api.client.SentinelHubClient.request_with_retry",
    "سينتينيلهوب_دونلودير_ابي_ميتاداتا_ميتاداتا_API": "sentinelhub_downloader.api.metadata.MetadataAPI",
    "سينتينيلهوب_دونلودير_ابي_ميتاداتا_ميتاداتا_API_جلب_بيوك_معلومات": "sentinelhub_downloader.api.metadata.MetadataAPI.get_byoc_info",
    "سينتينيلهوب_دونلودير_ابي_ميتاداتا_ميتاداتا_API_جلب_ستاك_معلومات": "sentinelhub_downloader.api.metadata.MetadataAPI.get_stac_info",
    "سينتينيلهوب_دونلودير_ابي_ميتاداتا_ميتاداتا_API_جلب_كوليكتيون_باند_ناميس": "sentinelhub_downloader.api.metadata.MetadataAPI.get_collection_band_names",
    "سينتينيلهوب_دونلودير_ابي_ميتاداتا_ميتاداتا_API_جلب_كوليكتيون_بيانات_نوع": "sentinelhub_downloader.api.metadata.MetadataAPI.get_collection_data_type",
    "سينتينيلهوب_دونلودير_ابي_ميتاداتا_ميتاداتا_API_جلب_كوليكتيون_نوداتا_قيمة": "sentinelhub_downloader.api.metadata.MetadataAPI.get_collection_nodata_value",
    "سينتينيلهوب_دونلودير_ابي_ميتاداتا_ميتاداتا_API_يكستراكت_باند_معلومات": "sentinelhub_downloader.api.metadata.MetadataAPI.extract_band_info",
    "سينتينيلهوب_دونلودير_ابي_مين_سينتينيل_هوب_API": "sentinelhub_downloader.api.main.SentinelHubAPI",
    "سينتينيلهوب_دونلودير_ابي_مين_سينتينيل_هوب_API_إنشاء_ديناميك_يفالسكريبت": "sentinelhub_downloader.api.main.SentinelHubAPI.create_dynamic_evalscript",
    "سينتينيلهوب_دونلودير_ابي_مين_سينتينيل_هوب_API_جلب_افيلابل_داتيس": "sentinelhub_downloader.api.main.SentinelHubAPI.get_available_dates",
    "سينتينيلهوب_دونلودير_ابي_مين_سينتينيل_هوب_API_جلب_بيوك_معلومات": "sentinelhub_downloader.api.main.SentinelHubAPI.get_byoc_info",
    "سينتينيلهوب_دونلودير_ابي_مين_سينتينيل_هوب_API_جلب_ستاك_معلومات": "sentinelhub_downloader.api.main.SentinelHubAPI.get_stac_info",
    "سينتينيلهوب_دونلودير_ابي_مين_سينتينيل_هوب_API_جلب_كوليكتيون_باند_ناميس": "sentinelhub_downloader.api.main.SentinelHubAPI.get_collection_band_names",
    "سينتينيلهوب_دونلودير_ابي_مين_سينتينيل_هوب_API_جلب_كوليكتيون_بيانات_نوع": "sentinelhub_downloader.api.main.SentinelHubAPI.get_collection_data_type",
    "سينتينيلهوب_دونلودير_ابي_مين_سينتينيل_هوب_API_جلب_كوليكتيون_معلومات": "sentinelhub_downloader.api.main.SentinelHubAPI.get_collection_info",
    "سينتينيلهوب_دونلودير_ابي_مين_سينتينيل_هوب_API_جلب_كوليكتيون_نوداتا_قيمة": "sentinelhub_downloader.api.main.SentinelHubAPI.get_collection_nodata_value",
    "سينتينيلهوب_دونلودير_ابي_مين_سينتينيل_هوب_API_دونلود_بيوك_تيميسيريس": "sentinelhub_downloader.api.main.SentinelHubAPI.download_byoc_timeseries",
    "سينتينيلهوب_دونلودير_ابي_مين_سينتينيل_هوب_API_دونلود_تيميسيريس": "sentinelhub_downloader.api.main.SentinelHubAPI.download_timeseries",
    "سينتينيلهوب_دونلودير_ابي_مين_سينتينيل_هوب_API_دونلود_يماج": "sentinelhub_downloader.api.main.SentinelHubAPI.download_image",
    "سينتينيلهوب_دونلودير_ابي_مين_سينتينيل_هوب_API_سيرتش_يماجيس": "sentinelhub_downloader.api.main.SentinelHubAPI.search_images",
    "سينتينيلهوب_دونلودير_ابي_مين_سينتينيل_هوب_API_يكستراكت_باند_معلومات": "sentinelhub_downloader.api.main.SentinelHubAPI.extract_band_info",
    "سينتينيلهوب_دونلودير_كلي_سيتوب_ابي_فروم_كونتيكست": "sentinelhub_downloader.cli.setup_api_from_context",
    "سينتينيلهوب_دونلودير_كلي_هل_ويد": "sentinelhub_downloader.cli.is_uuid",
    "سينتينيلهوب_دونلودير_وتيلس_بارس_بوكس": "sentinelhub_downloader.utils.parse_bbox",
    "سينتينيلهوب_دونلودير_وتيلس_بارس_تاريخ": "sentinelhub_downloader.utils.parse_date",
    "سينتينيلهوب_دونلودير_وتيلس_جلب_تاريخ_مدى": "sentinelhub_downloader.utils.get_date_range",
    "سينتينيلهوب_دونلودير_وتيلس_فورمات_وقت_ينتيرفال": "sentinelhub_downloader.utils.format_time_interval",
}

SH_DOWNLOADER_CONSTS = {
}

IMPORT_MODULES = ['sentinelhub_downloader', 'sentinelhub_downloader.api', 'sentinelhub_downloader.api.byoc', 'sentinelhub_downloader.api.catalog', 'sentinelhub_downloader.api.client', 'sentinelhub_downloader.api.downloader', 'sentinelhub_downloader.api.main', 'sentinelhub_downloader.api.metadata', 'sentinelhub_downloader.api.process', 'sentinelhub_downloader.cli', 'sentinelhub_downloader.config', 'sentinelhub_downloader.utils']
IMPORT_CHECK = r"(?<![\w.])(?:sentinelhub_downloader)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SH_DOWNLOADER_HELP = [
    "# sh_downloader - مكتبة sentinelhub_downloader للغة APL",
]

_SH_DOWNLOADER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sh_downloader_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SH_DOWNLOADER_CONSTS:
        return SH_DOWNLOADER_CONSTS[word]
    if word in SH_DOWNLOADER_FUNCS:
        return SH_DOWNLOADER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SH_DOWNLOADER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SH_DOWNLOADER_TOKEN.sub(_sh_downloader_replace, text)
