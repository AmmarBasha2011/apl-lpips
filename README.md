# مكتبة lpips للغة APL

مكتبة lpips للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `lpips`.

## التثبيت

```
عمار مكتبة تحميل lpips
```

أو من داخل مشروعك:

```apl
استورد lpips
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `lpips`، فلازم تكون متسطبة:

```
pip install lpips
```

## الكلمات اللي بتضيفها

**60 عنصراً عربياً** (الدوال: 60، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `لبيبس_بريترينيد_نيتوركس_اليكسنيت` | `lpips.pretrained_networks.alexnet` | دالة |
| `لبيبس_بريترينيد_نيتوركس_اليكسنيت_فوروارد` | `lpips.pretrained_networks.alexnet.forward` | دالة |
| `لبيبس_بريترينيد_نيتوركس_ريسنيت` | `lpips.pretrained_networks.resnet` | دالة |
| `لبيبس_بريترينيد_نيتوركس_ريسنيت_فوروارد` | `lpips.pretrained_networks.resnet.forward` | دالة |
| `لبيبس_بريترينيد_نيتوركس_سكويزينيت` | `lpips.pretrained_networks.squeezenet` | دالة |
| `لبيبس_بريترينيد_نيتوركس_سكويزينيت_فوروارد` | `lpips.pretrained_networks.squeezenet.forward` | دالة |
| `لبيبس_بريترينيد_نيتوركس_فج_16` | `lpips.pretrained_networks.vgg16` | دالة |
| `لبيبس_بريترينيد_نيتوركس_فج_16_فوروارد` | `lpips.pretrained_networks.vgg16.forward` | دالة |
| `لبيبس_بسنر` | `lpips.psnr` | دالة |
| `لبيبس_ترينير_ترينير` | `lpips.trainer.Trainer` | دالة |
| `لبيبس_ترينير_ترينير_اسم` | `lpips.trainer.Trainer.name` | دالة |
| `لبيبس_ترينير_ترينير_باكوارد_ترين` | `lpips.trainer.Trainer.backward_train` | دالة |
| `لبيبس_ترينير_ترينير_جلب_كورينت_فيسوالس` | `lpips.trainer.Trainer.get_current_visuals` | دالة |
| `لبيبس_ترينير_ترينير_جلب_كورينت_يرورس` | `lpips.trainer.Trainer.get_current_errors` | دالة |
| `لبيبس_ترينير_ترينير_جلب_يماج_باثس` | `lpips.trainer.Trainer.get_image_paths` | دالة |
| `لبيبس_ترينير_ترينير_حدّث_ليرنينج_معدل` | `lpips.trainer.Trainer.update_learning_rate` | دالة |
| `لبيبس_ترينير_ترينير_حمّل_نيتورك` | `lpips.trainer.Trainer.load_network` | دالة |
| `لبيبس_ترينير_ترينير_ساف` | `lpips.trainer.Trainer.save` | دالة |
| `لبيبس_ترينير_ترينير_ساف_دون` | `lpips.trainer.Trainer.save_done` | دالة |
| `لبيبس_ترينير_ترينير_ساف_نيتورك` | `lpips.trainer.Trainer.save_network` | دالة |
| `لبيبس_ترينير_ترينير_ضبط_ينبوت` | `lpips.trainer.Trainer.set_input` | دالة |
| `لبيبس_ترينير_ترينير_فوروارد` | `lpips.trainer.Trainer.forward` | دالة |
| `لبيبس_ترينير_ترينير_فوروارد_ترين` | `lpips.trainer.Trainer.forward_train` | دالة |
| `لبيبس_ترينير_ترينير_قيّد_ويغتس` | `lpips.trainer.Trainer.clamp_weights` | دالة |
| `لبيبس_ترينير_ترينير_كومبوت_اكوراسي` | `lpips.trainer.Trainer.compute_accuracy` | دالة |
| `لبيبس_ترينير_ترينير_وبتيميز_باراميتيرس` | `lpips.trainer.Trainer.optimize_parameters` | دالة |
| `لبيبس_ترينير_ترينير_ينيتياليز` | `lpips.trainer.Trainer.initialize` | دالة |
| `لبيبس_ترينير_سكور_2_افك_داتاسيت` | `lpips.trainer.score_2afc_dataset` | دالة |
| `لبيبس_ترينير_سكور_جند_داتاسيت` | `lpips.trainer.score_jnd_dataset` | دالة |
| `لبيبس_تينسور_2_تينسورلاب` | `lpips.tensor2tensorlab` | دالة |
| `لبيبس_تينسور_2_فيك` | `lpips.tensor2vec` | دالة |
| `لبيبس_تينسور_2_نب` | `lpips.tensor2np` | دالة |
| `لبيبس_تينسور_2_يم` | `lpips.tensor2im` | دالة |
| `لبيبس_تينسورلاب_2_تينسور` | `lpips.tensorlab2tensor` | دالة |
| `لبيبس_حمّل_يماج` | `lpips.load_image` | دالة |
| `لبيبس_دسيم` | `lpips.dssim` | دالة |
| `لبيبس_رجب_2_لاب` | `lpips.rgb2lab` | دالة |
| `لبيبس_فوك_اب` | `lpips.voc_ap` | دالة |
| `لبيبس_ل_2` | `lpips.l2` | دالة |
| `لبيبس_لبيبس_BCE_رانكينج_لوس` | `lpips.lpips.BCERankingLoss` | دالة |
| `لبيبس_لبيبس_BCE_رانكينج_لوس_فوروارد` | `lpips.lpips.BCERankingLoss.forward` | دالة |
| `لبيبس_لبيبس_DSSIM` | `lpips.lpips.DSSIM` | دالة |
| `لبيبس_لبيبس_DSSIM_فوروارد` | `lpips.lpips.DSSIM.forward` | دالة |
| `لبيبس_لبيبس_L2` | `lpips.lpips.L2` | دالة |
| `لبيبس_لبيبس_L2_فوروارد` | `lpips.lpips.L2.forward` | دالة |
| `لبيبس_لبيبس_LPIPS` | `lpips.lpips.LPIPS` | دالة |
| `لبيبس_لبيبس_LPIPS_فوروارد` | `lpips.lpips.LPIPS.forward` | دالة |
| `لبيبس_لبيبس_برينت_نيتورك` | `lpips.lpips.print_network` | دالة |
| `لبيبس_لبيبس_ديست_2_لوجيت_لير` | `lpips.lpips.Dist2LogitLayer` | دالة |
| `لبيبس_لبيبس_ديست_2_لوجيت_لير_فوروارد` | `lpips.lpips.Dist2LogitLayer.forward` | دالة |
| `لبيبس_لبيبس_سباتيال_متوسط` | `lpips.lpips.spatial_average` | دالة |
| `لبيبس_لبيبس_سكالينج_لير` | `lpips.lpips.ScalingLayer` | دالة |
| `لبيبس_لبيبس_سكالينج_لير_فوروارد` | `lpips.lpips.ScalingLayer.forward` | دالة |
| `لبيبس_لبيبس_فاك_نيت` | `lpips.lpips.FakeNet` | دالة |
| `لبيبس_لبيبس_نيت_لين_لير` | `lpips.lpips.NetLinLayer` | دالة |
| `لبيبس_لبيبس_نيت_لين_لير_فوروارد` | `lpips.lpips.NetLinLayer.forward` | دالة |
| `لبيبس_لبيبس_وبسامبل` | `lpips.lpips.upsample` | دالة |
| `لبيبس_نب_2_تينسور` | `lpips.np2tensor` | دالة |
| `لبيبس_نورماليز_تينسور` | `lpips.normalize_tensor` | دالة |
| `لبيبس_يم_2_تينسور` | `lpips.im2tensor` | دالة |
