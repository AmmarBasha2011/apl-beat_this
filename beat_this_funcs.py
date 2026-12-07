"""مولّد تلقائياً — مكتبة beat_this لـ APL.

مكتبة beat_this للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية beat_this، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BEAT_THIS_FUNCS = {
    "بيت_ثيس_بريبروسيسينج_حمّل_اوديو": "beat_this.preprocessing.load_audio",
    "بيت_ثيس_بريبروسيسينج_سجل_ميل_سبيكت": "beat_this.preprocessing.LogMelSpect",
    "بيت_ثيس_بريبروسيسينج_سجل_ميل_سبيكت_فوروارد": "beat_this.preprocessing.LogMelSpect.forward",
    "بيت_ثيس_كلي_جلب_بارسير": "beat_this.cli.get_parser",
    "بيت_ثيس_كلي_ديريف_اوتبوت_مسار": "beat_this.cli.derive_output_path",
    "بيت_ثيس_كلي_شغّل": "beat_this.cli.run",
    "بيت_ثيس_كلي_مين": "beat_this.cli.main",
    "بيت_ثيس_موديل_بوستبروسيسور_بوستبروسيسور": "beat_this.model.postprocessor.Postprocessor",
    "بيت_ثيس_موديل_بوستبروسيسور_بوستبروسيسور_بوستب_دبن": "beat_this.model.postprocessor.Postprocessor.postp_dbn",
    "بيت_ثيس_موديل_بوستبروسيسور_بوستبروسيسور_بوستب_مينيمال": "beat_this.model.postprocessor.Postprocessor.postp_minimal",
    "بيت_ثيس_موديل_بوستبروسيسور_ديدوبليكات_بيكس": "beat_this.model.postprocessor.deduplicate_peaks",
    "بيت_ثيس_موديل_بيت_تراكير_بارتيال_FT_ترانسفورمير": "beat_this.model.beat_tracker.PartialFTTransformer",
    "بيت_ثيس_موديل_بيت_تراكير_بارتيال_FT_ترانسفورمير_فوروارد": "beat_this.model.beat_tracker.PartialFTTransformer.forward",
    "بيت_ثيس_موديل_بيت_تراكير_بارتيال_روفورمير": "beat_this.model.beat_tracker.PartialRoformer",
    "بيت_ثيس_موديل_بيت_تراكير_بارتيال_روفورمير_فوروارد": "beat_this.model.beat_tracker.PartialRoformer.forward",
    "بيت_ثيس_موديل_بيت_تراكير_بيت_ثيس": "beat_this.model.beat_tracker.BeatThis",
    "بيت_ثيس_موديل_بيت_تراكير_بيت_ثيس_حالة_قاموس": "beat_this.model.beat_tracker.BeatThis.state_dict",
    "بيت_ثيس_موديل_بيت_تراكير_بيت_ثيس_فوروارد": "beat_this.model.beat_tracker.BeatThis.forward",
    "بيت_ثيس_موديل_بيت_تراكير_بيت_ثيس_ماك_ستيم": "beat_this.model.beat_tracker.BeatThis.make_stem",
    "بيت_ثيس_موديل_بيت_تراكير_بيت_ثيس_ماك_فرونتيند_بلوك": "beat_this.model.beat_tracker.BeatThis.make_frontend_block",
    "بيت_ثيس_موديل_بيت_تراكير_رأس": "beat_this.model.beat_tracker.Head",
    "بيت_ثيس_موديل_بيت_تراكير_رأس_فوروارد": "beat_this.model.beat_tracker.Head.forward",
    "بيت_ثيس_موديل_بيت_تراكير_مجموع_رأس": "beat_this.model.beat_tracker.SumHead",
    "بيت_ثيس_موديل_بيت_تراكير_مجموع_رأس_فوروارد": "beat_this.model.beat_tracker.SumHead.forward",
    "بيت_ثيس_موديل_روفورمير_RMS_نورم": "beat_this.model.roformer.RMSNorm",
    "بيت_ثيس_موديل_روفورمير_RMS_نورم_فوروارد": "beat_this.model.roformer.RMSNorm.forward",
    "بيت_ثيس_موديل_روفورمير_اتينتيون": "beat_this.model.roformer.Attention",
    "بيت_ثيس_موديل_روفورمير_اتينتيون_فوروارد": "beat_this.model.roformer.Attention.forward",
    "بيت_ثيس_موديل_روفورمير_اتيند": "beat_this.model.roformer.Attend",
    "بيت_ثيس_موديل_روفورمير_اتيند_فوروارد": "beat_this.model.roformer.Attend.forward",
    "بيت_ثيس_موديل_روفورمير_ترانسفورمير": "beat_this.model.roformer.Transformer",
    "بيت_ثيس_موديل_روفورمير_ترانسفورمير_فوروارد": "beat_this.model.roformer.Transformer.forward",
    "بيت_ثيس_موديل_روفورمير_فيد_فوروارد": "beat_this.model.roformer.FeedForward",
    "بيت_ثيس_موديل_روفورمير_فيد_فوروارد_فوروارد": "beat_this.model.roformer.FeedForward.forward",
    "بيت_ثيس_موديل_روفورمير_يكسيستس": "beat_this.model.roformer.exists",
    "بيت_ثيس_موديل_لوس_سبليتيد_شيفت_توليرانت_BCE_لوس": "beat_this.model.loss.SplittedShiftTolerantBCELoss",
    "بيت_ثيس_موديل_لوس_سبليتيد_شيفت_توليرانت_BCE_لوس_سبريد": "beat_this.model.loss.SplittedShiftTolerantBCELoss.spread",
    "بيت_ثيس_موديل_لوس_سبليتيد_شيفت_توليرانت_BCE_لوس_فوروارد": "beat_this.model.loss.SplittedShiftTolerantBCELoss.forward",
    "بيت_ثيس_موديل_لوس_سبليتيد_شيفت_توليرانت_BCE_لوس_كروب": "beat_this.model.loss.SplittedShiftTolerantBCELoss.crop",
    "بيت_ثيس_موديل_لوس_شيفت_توليرانت_BCE_لوس": "beat_this.model.loss.ShiftTolerantBCELoss",
    "بيت_ثيس_موديل_لوس_شيفت_توليرانت_BCE_لوس_سبريد": "beat_this.model.loss.ShiftTolerantBCELoss.spread",
    "بيت_ثيس_موديل_لوس_شيفت_توليرانت_BCE_لوس_فوروارد": "beat_this.model.loss.ShiftTolerantBCELoss.forward",
    "بيت_ثيس_موديل_لوس_شيفت_توليرانت_BCE_لوس_كروب": "beat_this.model.loss.ShiftTolerantBCELoss.crop",
    "بيت_ثيس_موديل_لوس_ماسكيد_BCE_لوس": "beat_this.model.loss.MaskedBCELoss",
    "بيت_ثيس_موديل_لوس_ماسكيد_BCE_لوس_فوروارد": "beat_this.model.loss.MaskedBCELoss.forward",
    "بيت_ثيس_وتيلس_ريبلاك_حالة_قاموس_مفتاح": "beat_this.utils.replace_state_dict_key",
    "بيت_ثيس_وتيلس_ساف_بيت_تسف": "beat_this.utils.save_beat_tsv",
    "بيت_ثيس_وتيلس_فهرس_إلى_فراميويس": "beat_this.utils.index_to_framewise",
    "بيت_ثيس_وتيلس_فيلينام_إلى_اوجمينتاتيون": "beat_this.utils.filename_to_augmentation",
    "بيت_ثيس_وتيلس_ينفير_بيت_أرقام": "beat_this.utils.infer_beat_numbers",
    "بيت_ثيس_ينفيرينك_اجريجات_بريديكتيون": "beat_this.inference.aggregate_prediction",
    "بيت_ثيس_ينفيرينك_اوديو_2_بيتس": "beat_this.inference.Audio2Beats",
    "بيت_ثيس_ينفيرينك_اوديو_2_فراميس": "beat_this.inference.Audio2Frames",
    "بيت_ثيس_ينفيرينك_اوديو_2_فراميس_سيجنال_2_سبيكت": "beat_this.inference.Audio2Frames.signal2spect",
    "بيت_ثيس_ينفيرينك_حمّل_تشيكبوينت": "beat_this.inference.load_checkpoint",
    "بيت_ثيس_ينفيرينك_حمّل_موديل": "beat_this.inference.load_model",
    "بيت_ثيس_ينفيرينك_زيروباد": "beat_this.inference.zeropad",
    "بيت_ثيس_ينفيرينك_سبيكت_2_فراميس": "beat_this.inference.Spect2Frames",
    "بيت_ثيس_ينفيرينك_سبيكت_2_فراميس_سبيكت_2_فراميس": "beat_this.inference.Spect2Frames.spect2frames",
    "بيت_ثيس_ينفيرينك_قسّم_بريديكت_اجريجات": "beat_this.inference.split_predict_aggregate",
    "بيت_ثيس_ينفيرينك_قسّم_بيك": "beat_this.inference.split_piece",
    "بيت_ثيس_ينفيرينك_ملف_2_بيتس": "beat_this.inference.File2Beats",
    "بيت_ثيس_ينفيرينك_ملف_2_ملف": "beat_this.inference.File2File",
}

BEAT_THIS_CONSTS = {
    "بيت_ثيس_ينفيرينك_تشيكبوينت_URL": "beat_this.inference.CHECKPOINT_URL",
}

IMPORT_MODULES = ['beat_this', 'beat_this.cli', 'beat_this.inference', 'beat_this.model.beat_tracker', 'beat_this.model.loss', 'beat_this.model.postprocessor', 'beat_this.model.roformer', 'beat_this.preprocessing', 'beat_this.utils']
IMPORT_CHECK = r"(?<![\w.])(?:beat_this)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BEAT_THIS_HELP = [
    "# beat_this - مكتبة beat_this للغة APL",
]

_BEAT_THIS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _beat_this_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BEAT_THIS_CONSTS:
        return BEAT_THIS_CONSTS[word]
    if word in BEAT_THIS_FUNCS:
        return BEAT_THIS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BEAT_THIS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BEAT_THIS_TOKEN.sub(_beat_this_replace, text)
