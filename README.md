# مكتبة sh_downloader للغة APL

مكتبة sentinelhub_downloader للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `sentinelhub_downloader`.

## التثبيت

```
عمار مكتبة تحميل sh_downloader
```

أو من داخل مشروعك:

```apl
استورد sentinelhub_downloader
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `sentinelhub_downloader`، فلازم تكون متسطبة:

```
pip install sh-downloader
```

## الكلمات اللي بتضيفها

**60 عنصراً عربياً** (الدوال: 60، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سينتينيلهوب_دونلودير_إعداد_إعداد` | `sentinelhub_downloader.config.Config` | دالة |
| `سينتينيلهوب_دونلودير_إعداد_إعداد_جلب` | `sentinelhub_downloader.config.Config.get` | دالة |
| `سينتينيلهوب_دونلودير_إعداد_إعداد_حمّل_إعداد` | `sentinelhub_downloader.config.Config.load_config` | دالة |
| `سينتينيلهوب_دونلودير_إعداد_إعداد_ساف_إعداد` | `sentinelhub_downloader.config.Config.save_config` | دالة |
| `سينتينيلهوب_دونلودير_إعداد_إعداد_ضبط` | `sentinelhub_downloader.config.Config.set` | دالة |
| `سينتينيلهوب_دونلودير_إعداد_إعداد_كونفيجور_ويزارد` | `sentinelhub_downloader.config.Config.configure_wizard` | دالة |
| `سينتينيلهوب_دونلودير_إعداد_إعداد_هل_كونفيجوريد` | `sentinelhub_downloader.config.Config.is_configured` | دالة |
| `سينتينيلهوب_دونلودير_ابي_بروسيس_بروسيس_API` | `sentinelhub_downloader.api.process.ProcessAPI` | دالة |
| `سينتينيلهوب_دونلودير_ابي_بروسيس_بروسيس_API_إنشاء_ديناميك_يفالسكريبت` | `sentinelhub_downloader.api.process.ProcessAPI.create_dynamic_evalscript` | دالة |
| `سينتينيلهوب_دونلودير_ابي_بروسيس_بروسيس_API_بروسيس_يماج` | `sentinelhub_downloader.api.process.ProcessAPI.process_image` | دالة |
| `سينتينيلهوب_دونلودير_ابي_بيوك_بيوكابي` | `sentinelhub_downloader.api.byoc.BYOCAPI` | دالة |
| `سينتينيلهوب_دونلودير_ابي_بيوك_بيوكابي_دونلود_بيوك_تيميسيريس` | `sentinelhub_downloader.api.byoc.BYOCAPI.download_byoc_timeseries` | دالة |
| `سينتينيلهوب_دونلودير_ابي_دونلودير_دونلودير_API` | `sentinelhub_downloader.api.downloader.DownloaderAPI` | دالة |
| `سينتينيلهوب_دونلودير_ابي_دونلودير_دونلودير_API_دونلود_يماج` | `sentinelhub_downloader.api.downloader.DownloaderAPI.download_image` | دالة |
| `سينتينيلهوب_دونلودير_ابي_سينتينيل_هوب_API` | `sentinelhub_downloader.api.SentinelHubAPI` | دالة |
| `سينتينيلهوب_دونلودير_ابي_سينتينيل_هوب_API_إنشاء_ديناميك_يفالسكريبت` | `sentinelhub_downloader.api.SentinelHubAPI.create_dynamic_evalscript` | دالة |
| `سينتينيلهوب_دونلودير_ابي_سينتينيل_هوب_API_جلب_افتراضي_يفالسكريبت` | `sentinelhub_downloader.api.SentinelHubAPI.get_default_evalscript` | دالة |
| `سينتينيلهوب_دونلودير_ابي_سينتينيل_هوب_API_جلب_ستاك_فيتور` | `sentinelhub_downloader.api.SentinelHubAPI.get_stac_feature` | دالة |
| `سينتينيلهوب_دونلودير_ابي_سينتينيل_هوب_API_جلب_ستاك_معلومات` | `sentinelhub_downloader.api.SentinelHubAPI.get_stac_info` | دالة |
| `سينتينيلهوب_دونلودير_ابي_سينتينيل_هوب_API_جلب_كوليكتيون_بيانات_نوع` | `sentinelhub_downloader.api.SentinelHubAPI.get_collection_data_type` | دالة |
| `سينتينيلهوب_دونلودير_ابي_سينتينيل_هوب_API_جلب_كوليكتيون_نوداتا_قيمة` | `sentinelhub_downloader.api.SentinelHubAPI.get_collection_nodata_value` | دالة |
| `سينتينيلهوب_دونلودير_ابي_سينتينيل_هوب_API_دونلود_بيوك_تيميسيريس` | `sentinelhub_downloader.api.SentinelHubAPI.download_byoc_timeseries` | دالة |
| `سينتينيلهوب_دونلودير_ابي_سينتينيل_هوب_API_سيرتش_يماجيس` | `sentinelhub_downloader.api.SentinelHubAPI.search_images` | دالة |
| `سينتينيلهوب_دونلودير_ابي_سينتينيل_هوب_API_يكستراكت_باند_معلومات` | `sentinelhub_downloader.api.SentinelHubAPI.extract_band_info` | دالة |
| `سينتينيلهوب_دونلودير_ابي_كاتالوج_كاتالوج_API` | `sentinelhub_downloader.api.catalog.CatalogAPI` | دالة |
| `سينتينيلهوب_دونلودير_ابي_كاتالوج_كاتالوج_API_جلب_افيلابل_داتيس` | `sentinelhub_downloader.api.catalog.CatalogAPI.get_available_dates` | دالة |
| `سينتينيلهوب_دونلودير_ابي_كاتالوج_كاتالوج_API_جلب_ستاك_فيتور` | `sentinelhub_downloader.api.catalog.CatalogAPI.get_stac_feature` | دالة |
| `سينتينيلهوب_دونلودير_ابي_كاتالوج_كاتالوج_API_سيرتش_يماجيس` | `sentinelhub_downloader.api.catalog.CatalogAPI.search_images` | دالة |
| `سينتينيلهوب_دونلودير_ابي_كلينت_سينتينيل_هوب_كلينت` | `sentinelhub_downloader.api.client.SentinelHubClient` | دالة |
| `سينتينيلهوب_دونلودير_ابي_كلينت_سينتينيل_هوب_كلينت_بوست` | `sentinelhub_downloader.api.client.SentinelHubClient.post` | دالة |
| `سينتينيلهوب_دونلودير_ابي_كلينت_سينتينيل_هوب_كلينت_جلب` | `sentinelhub_downloader.api.client.SentinelHubClient.get` | دالة |
| `سينتينيلهوب_دونلودير_ابي_كلينت_سينتينيل_هوب_كلينت_جلب_ش_إعداد` | `sentinelhub_downloader.api.client.SentinelHubClient.get_sh_config` | دالة |
| `سينتينيلهوب_دونلودير_ابي_كلينت_سينتينيل_هوب_كلينت_ريكويست_ويث_إعادة_محاولة` | `sentinelhub_downloader.api.client.SentinelHubClient.request_with_retry` | دالة |
| `سينتينيلهوب_دونلودير_ابي_ميتاداتا_ميتاداتا_API` | `sentinelhub_downloader.api.metadata.MetadataAPI` | دالة |
| `سينتينيلهوب_دونلودير_ابي_ميتاداتا_ميتاداتا_API_جلب_بيوك_معلومات` | `sentinelhub_downloader.api.metadata.MetadataAPI.get_byoc_info` | دالة |
| `سينتينيلهوب_دونلودير_ابي_ميتاداتا_ميتاداتا_API_جلب_ستاك_معلومات` | `sentinelhub_downloader.api.metadata.MetadataAPI.get_stac_info` | دالة |
| `سينتينيلهوب_دونلودير_ابي_ميتاداتا_ميتاداتا_API_جلب_كوليكتيون_باند_ناميس` | `sentinelhub_downloader.api.metadata.MetadataAPI.get_collection_band_names` | دالة |
| `سينتينيلهوب_دونلودير_ابي_ميتاداتا_ميتاداتا_API_جلب_كوليكتيون_بيانات_نوع` | `sentinelhub_downloader.api.metadata.MetadataAPI.get_collection_data_type` | دالة |
| `سينتينيلهوب_دونلودير_ابي_ميتاداتا_ميتاداتا_API_جلب_كوليكتيون_نوداتا_قيمة` | `sentinelhub_downloader.api.metadata.MetadataAPI.get_collection_nodata_value` | دالة |
| `سينتينيلهوب_دونلودير_ابي_ميتاداتا_ميتاداتا_API_يكستراكت_باند_معلومات` | `sentinelhub_downloader.api.metadata.MetadataAPI.extract_band_info` | دالة |
| `سينتينيلهوب_دونلودير_ابي_مين_سينتينيل_هوب_API` | `sentinelhub_downloader.api.main.SentinelHubAPI` | دالة |
| `سينتينيلهوب_دونلودير_ابي_مين_سينتينيل_هوب_API_إنشاء_ديناميك_يفالسكريبت` | `sentinelhub_downloader.api.main.SentinelHubAPI.create_dynamic_evalscript` | دالة |
| `سينتينيلهوب_دونلودير_ابي_مين_سينتينيل_هوب_API_جلب_افيلابل_داتيس` | `sentinelhub_downloader.api.main.SentinelHubAPI.get_available_dates` | دالة |
| `سينتينيلهوب_دونلودير_ابي_مين_سينتينيل_هوب_API_جلب_بيوك_معلومات` | `sentinelhub_downloader.api.main.SentinelHubAPI.get_byoc_info` | دالة |
| `سينتينيلهوب_دونلودير_ابي_مين_سينتينيل_هوب_API_جلب_ستاك_معلومات` | `sentinelhub_downloader.api.main.SentinelHubAPI.get_stac_info` | دالة |
| `سينتينيلهوب_دونلودير_ابي_مين_سينتينيل_هوب_API_جلب_كوليكتيون_باند_ناميس` | `sentinelhub_downloader.api.main.SentinelHubAPI.get_collection_band_names` | دالة |
| `سينتينيلهوب_دونلودير_ابي_مين_سينتينيل_هوب_API_جلب_كوليكتيون_بيانات_نوع` | `sentinelhub_downloader.api.main.SentinelHubAPI.get_collection_data_type` | دالة |
| `سينتينيلهوب_دونلودير_ابي_مين_سينتينيل_هوب_API_جلب_كوليكتيون_معلومات` | `sentinelhub_downloader.api.main.SentinelHubAPI.get_collection_info` | دالة |
| `سينتينيلهوب_دونلودير_ابي_مين_سينتينيل_هوب_API_جلب_كوليكتيون_نوداتا_قيمة` | `sentinelhub_downloader.api.main.SentinelHubAPI.get_collection_nodata_value` | دالة |
| `سينتينيلهوب_دونلودير_ابي_مين_سينتينيل_هوب_API_دونلود_بيوك_تيميسيريس` | `sentinelhub_downloader.api.main.SentinelHubAPI.download_byoc_timeseries` | دالة |
| `سينتينيلهوب_دونلودير_ابي_مين_سينتينيل_هوب_API_دونلود_تيميسيريس` | `sentinelhub_downloader.api.main.SentinelHubAPI.download_timeseries` | دالة |
| `سينتينيلهوب_دونلودير_ابي_مين_سينتينيل_هوب_API_دونلود_يماج` | `sentinelhub_downloader.api.main.SentinelHubAPI.download_image` | دالة |
| `سينتينيلهوب_دونلودير_ابي_مين_سينتينيل_هوب_API_سيرتش_يماجيس` | `sentinelhub_downloader.api.main.SentinelHubAPI.search_images` | دالة |
| `سينتينيلهوب_دونلودير_ابي_مين_سينتينيل_هوب_API_يكستراكت_باند_معلومات` | `sentinelhub_downloader.api.main.SentinelHubAPI.extract_band_info` | دالة |
| `سينتينيلهوب_دونلودير_كلي_سيتوب_ابي_فروم_كونتيكست` | `sentinelhub_downloader.cli.setup_api_from_context` | دالة |
| `سينتينيلهوب_دونلودير_كلي_هل_ويد` | `sentinelhub_downloader.cli.is_uuid` | دالة |
| `سينتينيلهوب_دونلودير_وتيلس_بارس_بوكس` | `sentinelhub_downloader.utils.parse_bbox` | دالة |
| `سينتينيلهوب_دونلودير_وتيلس_بارس_تاريخ` | `sentinelhub_downloader.utils.parse_date` | دالة |
| `سينتينيلهوب_دونلودير_وتيلس_جلب_تاريخ_مدى` | `sentinelhub_downloader.utils.get_date_range` | دالة |
| `سينتينيلهوب_دونلودير_وتيلس_فورمات_وقت_ينتيرفال` | `sentinelhub_downloader.utils.format_time_interval` | دالة |
