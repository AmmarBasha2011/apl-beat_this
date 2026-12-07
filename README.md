# مكتبة beat_this للغة APL

مكتبة beat_this للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `beat_this`.

## التثبيت

```
عمار مكتبة تحميل beat_this
```

أو من داخل مشروعك:

```apl
استورد beat_this
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `beat_this`، فلازم تكون متسطبة:

```
pip install beat-this
```

## الكلمات اللي بتضيفها

**64 عنصراً عربياً** (الدوال: 63، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيت_ثيس_بريبروسيسينج_حمّل_اوديو` | `beat_this.preprocessing.load_audio` | دالة |
| `بيت_ثيس_بريبروسيسينج_سجل_ميل_سبيكت` | `beat_this.preprocessing.LogMelSpect` | دالة |
| `بيت_ثيس_بريبروسيسينج_سجل_ميل_سبيكت_فوروارد` | `beat_this.preprocessing.LogMelSpect.forward` | دالة |
| `بيت_ثيس_كلي_جلب_بارسير` | `beat_this.cli.get_parser` | دالة |
| `بيت_ثيس_كلي_ديريف_اوتبوت_مسار` | `beat_this.cli.derive_output_path` | دالة |
| `بيت_ثيس_كلي_شغّل` | `beat_this.cli.run` | دالة |
| `بيت_ثيس_كلي_مين` | `beat_this.cli.main` | دالة |
| `بيت_ثيس_موديل_بوستبروسيسور_بوستبروسيسور` | `beat_this.model.postprocessor.Postprocessor` | دالة |
| `بيت_ثيس_موديل_بوستبروسيسور_بوستبروسيسور_بوستب_دبن` | `beat_this.model.postprocessor.Postprocessor.postp_dbn` | دالة |
| `بيت_ثيس_موديل_بوستبروسيسور_بوستبروسيسور_بوستب_مينيمال` | `beat_this.model.postprocessor.Postprocessor.postp_minimal` | دالة |
| `بيت_ثيس_موديل_بوستبروسيسور_ديدوبليكات_بيكس` | `beat_this.model.postprocessor.deduplicate_peaks` | دالة |
| `بيت_ثيس_موديل_بيت_تراكير_بارتيال_FT_ترانسفورمير` | `beat_this.model.beat_tracker.PartialFTTransformer` | دالة |
| `بيت_ثيس_موديل_بيت_تراكير_بارتيال_FT_ترانسفورمير_فوروارد` | `beat_this.model.beat_tracker.PartialFTTransformer.forward` | دالة |
| `بيت_ثيس_موديل_بيت_تراكير_بارتيال_روفورمير` | `beat_this.model.beat_tracker.PartialRoformer` | دالة |
| `بيت_ثيس_موديل_بيت_تراكير_بارتيال_روفورمير_فوروارد` | `beat_this.model.beat_tracker.PartialRoformer.forward` | دالة |
| `بيت_ثيس_موديل_بيت_تراكير_بيت_ثيس` | `beat_this.model.beat_tracker.BeatThis` | دالة |
| `بيت_ثيس_موديل_بيت_تراكير_بيت_ثيس_حالة_قاموس` | `beat_this.model.beat_tracker.BeatThis.state_dict` | دالة |
| `بيت_ثيس_موديل_بيت_تراكير_بيت_ثيس_فوروارد` | `beat_this.model.beat_tracker.BeatThis.forward` | دالة |
| `بيت_ثيس_موديل_بيت_تراكير_بيت_ثيس_ماك_ستيم` | `beat_this.model.beat_tracker.BeatThis.make_stem` | دالة |
| `بيت_ثيس_موديل_بيت_تراكير_بيت_ثيس_ماك_فرونتيند_بلوك` | `beat_this.model.beat_tracker.BeatThis.make_frontend_block` | دالة |
| `بيت_ثيس_موديل_بيت_تراكير_رأس` | `beat_this.model.beat_tracker.Head` | دالة |
| `بيت_ثيس_موديل_بيت_تراكير_رأس_فوروارد` | `beat_this.model.beat_tracker.Head.forward` | دالة |
| `بيت_ثيس_موديل_بيت_تراكير_مجموع_رأس` | `beat_this.model.beat_tracker.SumHead` | دالة |
| `بيت_ثيس_موديل_بيت_تراكير_مجموع_رأس_فوروارد` | `beat_this.model.beat_tracker.SumHead.forward` | دالة |
| `بيت_ثيس_موديل_روفورمير_RMS_نورم` | `beat_this.model.roformer.RMSNorm` | دالة |
| `بيت_ثيس_موديل_روفورمير_RMS_نورم_فوروارد` | `beat_this.model.roformer.RMSNorm.forward` | دالة |
| `بيت_ثيس_موديل_روفورمير_اتينتيون` | `beat_this.model.roformer.Attention` | دالة |
| `بيت_ثيس_موديل_روفورمير_اتينتيون_فوروارد` | `beat_this.model.roformer.Attention.forward` | دالة |
| `بيت_ثيس_موديل_روفورمير_اتيند` | `beat_this.model.roformer.Attend` | دالة |
| `بيت_ثيس_موديل_روفورمير_اتيند_فوروارد` | `beat_this.model.roformer.Attend.forward` | دالة |
| `بيت_ثيس_موديل_روفورمير_ترانسفورمير` | `beat_this.model.roformer.Transformer` | دالة |
| `بيت_ثيس_موديل_روفورمير_ترانسفورمير_فوروارد` | `beat_this.model.roformer.Transformer.forward` | دالة |
| `بيت_ثيس_موديل_روفورمير_فيد_فوروارد` | `beat_this.model.roformer.FeedForward` | دالة |
| `بيت_ثيس_موديل_روفورمير_فيد_فوروارد_فوروارد` | `beat_this.model.roformer.FeedForward.forward` | دالة |
| `بيت_ثيس_موديل_روفورمير_يكسيستس` | `beat_this.model.roformer.exists` | دالة |
| `بيت_ثيس_موديل_لوس_سبليتيد_شيفت_توليرانت_BCE_لوس` | `beat_this.model.loss.SplittedShiftTolerantBCELoss` | دالة |
| `بيت_ثيس_موديل_لوس_سبليتيد_شيفت_توليرانت_BCE_لوس_سبريد` | `beat_this.model.loss.SplittedShiftTolerantBCELoss.spread` | دالة |
| `بيت_ثيس_موديل_لوس_سبليتيد_شيفت_توليرانت_BCE_لوس_فوروارد` | `beat_this.model.loss.SplittedShiftTolerantBCELoss.forward` | دالة |
| `بيت_ثيس_موديل_لوس_سبليتيد_شيفت_توليرانت_BCE_لوس_كروب` | `beat_this.model.loss.SplittedShiftTolerantBCELoss.crop` | دالة |
| `بيت_ثيس_موديل_لوس_شيفت_توليرانت_BCE_لوس` | `beat_this.model.loss.ShiftTolerantBCELoss` | دالة |
| `بيت_ثيس_موديل_لوس_شيفت_توليرانت_BCE_لوس_سبريد` | `beat_this.model.loss.ShiftTolerantBCELoss.spread` | دالة |
| `بيت_ثيس_موديل_لوس_شيفت_توليرانت_BCE_لوس_فوروارد` | `beat_this.model.loss.ShiftTolerantBCELoss.forward` | دالة |
| `بيت_ثيس_موديل_لوس_شيفت_توليرانت_BCE_لوس_كروب` | `beat_this.model.loss.ShiftTolerantBCELoss.crop` | دالة |
| `بيت_ثيس_موديل_لوس_ماسكيد_BCE_لوس` | `beat_this.model.loss.MaskedBCELoss` | دالة |
| `بيت_ثيس_موديل_لوس_ماسكيد_BCE_لوس_فوروارد` | `beat_this.model.loss.MaskedBCELoss.forward` | دالة |
| `بيت_ثيس_وتيلس_ريبلاك_حالة_قاموس_مفتاح` | `beat_this.utils.replace_state_dict_key` | دالة |
| `بيت_ثيس_وتيلس_ساف_بيت_تسف` | `beat_this.utils.save_beat_tsv` | دالة |
| `بيت_ثيس_وتيلس_فهرس_إلى_فراميويس` | `beat_this.utils.index_to_framewise` | دالة |
| `بيت_ثيس_وتيلس_فيلينام_إلى_اوجمينتاتيون` | `beat_this.utils.filename_to_augmentation` | دالة |
| `بيت_ثيس_وتيلس_ينفير_بيت_أرقام` | `beat_this.utils.infer_beat_numbers` | دالة |
| `بيت_ثيس_ينفيرينك_اجريجات_بريديكتيون` | `beat_this.inference.aggregate_prediction` | دالة |
| `بيت_ثيس_ينفيرينك_اوديو_2_بيتس` | `beat_this.inference.Audio2Beats` | دالة |
| `بيت_ثيس_ينفيرينك_اوديو_2_فراميس` | `beat_this.inference.Audio2Frames` | دالة |
| `بيت_ثيس_ينفيرينك_اوديو_2_فراميس_سيجنال_2_سبيكت` | `beat_this.inference.Audio2Frames.signal2spect` | دالة |
| `بيت_ثيس_ينفيرينك_حمّل_تشيكبوينت` | `beat_this.inference.load_checkpoint` | دالة |
| `بيت_ثيس_ينفيرينك_حمّل_موديل` | `beat_this.inference.load_model` | دالة |
| `بيت_ثيس_ينفيرينك_زيروباد` | `beat_this.inference.zeropad` | دالة |
| `بيت_ثيس_ينفيرينك_سبيكت_2_فراميس` | `beat_this.inference.Spect2Frames` | دالة |
| `بيت_ثيس_ينفيرينك_سبيكت_2_فراميس_سبيكت_2_فراميس` | `beat_this.inference.Spect2Frames.spect2frames` | دالة |
| `بيت_ثيس_ينفيرينك_قسّم_بريديكت_اجريجات` | `beat_this.inference.split_predict_aggregate` | دالة |
| `بيت_ثيس_ينفيرينك_قسّم_بيك` | `beat_this.inference.split_piece` | دالة |
| `بيت_ثيس_ينفيرينك_ملف_2_بيتس` | `beat_this.inference.File2Beats` | دالة |
| `بيت_ثيس_ينفيرينك_ملف_2_ملف` | `beat_this.inference.File2File` | دالة |
| `بيت_ثيس_ينفيرينك_تشيكبوينت_URL` | `beat_this.inference.CHECKPOINT_URL` | ثابت |
