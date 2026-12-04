"""مولّد تلقائياً — مكتبة lpips لـ APL.

مكتبة lpips للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية lpips، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LPIPS_FUNCS = {
    "لبيبس_بريترينيد_نيتوركس_اليكسنيت": "lpips.pretrained_networks.alexnet",
    "لبيبس_بريترينيد_نيتوركس_اليكسنيت_فوروارد": "lpips.pretrained_networks.alexnet.forward",
    "لبيبس_بريترينيد_نيتوركس_ريسنيت": "lpips.pretrained_networks.resnet",
    "لبيبس_بريترينيد_نيتوركس_ريسنيت_فوروارد": "lpips.pretrained_networks.resnet.forward",
    "لبيبس_بريترينيد_نيتوركس_سكويزينيت": "lpips.pretrained_networks.squeezenet",
    "لبيبس_بريترينيد_نيتوركس_سكويزينيت_فوروارد": "lpips.pretrained_networks.squeezenet.forward",
    "لبيبس_بريترينيد_نيتوركس_فج_16": "lpips.pretrained_networks.vgg16",
    "لبيبس_بريترينيد_نيتوركس_فج_16_فوروارد": "lpips.pretrained_networks.vgg16.forward",
    "لبيبس_بسنر": "lpips.psnr",
    "لبيبس_ترينير_ترينير": "lpips.trainer.Trainer",
    "لبيبس_ترينير_ترينير_اسم": "lpips.trainer.Trainer.name",
    "لبيبس_ترينير_ترينير_باكوارد_ترين": "lpips.trainer.Trainer.backward_train",
    "لبيبس_ترينير_ترينير_جلب_كورينت_فيسوالس": "lpips.trainer.Trainer.get_current_visuals",
    "لبيبس_ترينير_ترينير_جلب_كورينت_يرورس": "lpips.trainer.Trainer.get_current_errors",
    "لبيبس_ترينير_ترينير_جلب_يماج_باثس": "lpips.trainer.Trainer.get_image_paths",
    "لبيبس_ترينير_ترينير_حدّث_ليرنينج_معدل": "lpips.trainer.Trainer.update_learning_rate",
    "لبيبس_ترينير_ترينير_حمّل_نيتورك": "lpips.trainer.Trainer.load_network",
    "لبيبس_ترينير_ترينير_ساف": "lpips.trainer.Trainer.save",
    "لبيبس_ترينير_ترينير_ساف_دون": "lpips.trainer.Trainer.save_done",
    "لبيبس_ترينير_ترينير_ساف_نيتورك": "lpips.trainer.Trainer.save_network",
    "لبيبس_ترينير_ترينير_ضبط_ينبوت": "lpips.trainer.Trainer.set_input",
    "لبيبس_ترينير_ترينير_فوروارد": "lpips.trainer.Trainer.forward",
    "لبيبس_ترينير_ترينير_فوروارد_ترين": "lpips.trainer.Trainer.forward_train",
    "لبيبس_ترينير_ترينير_قيّد_ويغتس": "lpips.trainer.Trainer.clamp_weights",
    "لبيبس_ترينير_ترينير_كومبوت_اكوراسي": "lpips.trainer.Trainer.compute_accuracy",
    "لبيبس_ترينير_ترينير_وبتيميز_باراميتيرس": "lpips.trainer.Trainer.optimize_parameters",
    "لبيبس_ترينير_ترينير_ينيتياليز": "lpips.trainer.Trainer.initialize",
    "لبيبس_ترينير_سكور_2_افك_داتاسيت": "lpips.trainer.score_2afc_dataset",
    "لبيبس_ترينير_سكور_جند_داتاسيت": "lpips.trainer.score_jnd_dataset",
    "لبيبس_تينسور_2_تينسورلاب": "lpips.tensor2tensorlab",
    "لبيبس_تينسور_2_فيك": "lpips.tensor2vec",
    "لبيبس_تينسور_2_نب": "lpips.tensor2np",
    "لبيبس_تينسور_2_يم": "lpips.tensor2im",
    "لبيبس_تينسورلاب_2_تينسور": "lpips.tensorlab2tensor",
    "لبيبس_حمّل_يماج": "lpips.load_image",
    "لبيبس_دسيم": "lpips.dssim",
    "لبيبس_رجب_2_لاب": "lpips.rgb2lab",
    "لبيبس_فوك_اب": "lpips.voc_ap",
    "لبيبس_ل_2": "lpips.l2",
    "لبيبس_لبيبس_BCE_رانكينج_لوس": "lpips.lpips.BCERankingLoss",
    "لبيبس_لبيبس_BCE_رانكينج_لوس_فوروارد": "lpips.lpips.BCERankingLoss.forward",
    "لبيبس_لبيبس_DSSIM": "lpips.lpips.DSSIM",
    "لبيبس_لبيبس_DSSIM_فوروارد": "lpips.lpips.DSSIM.forward",
    "لبيبس_لبيبس_L2": "lpips.lpips.L2",
    "لبيبس_لبيبس_L2_فوروارد": "lpips.lpips.L2.forward",
    "لبيبس_لبيبس_LPIPS": "lpips.lpips.LPIPS",
    "لبيبس_لبيبس_LPIPS_فوروارد": "lpips.lpips.LPIPS.forward",
    "لبيبس_لبيبس_برينت_نيتورك": "lpips.lpips.print_network",
    "لبيبس_لبيبس_ديست_2_لوجيت_لير": "lpips.lpips.Dist2LogitLayer",
    "لبيبس_لبيبس_ديست_2_لوجيت_لير_فوروارد": "lpips.lpips.Dist2LogitLayer.forward",
    "لبيبس_لبيبس_سباتيال_متوسط": "lpips.lpips.spatial_average",
    "لبيبس_لبيبس_سكالينج_لير": "lpips.lpips.ScalingLayer",
    "لبيبس_لبيبس_سكالينج_لير_فوروارد": "lpips.lpips.ScalingLayer.forward",
    "لبيبس_لبيبس_فاك_نيت": "lpips.lpips.FakeNet",
    "لبيبس_لبيبس_نيت_لين_لير": "lpips.lpips.NetLinLayer",
    "لبيبس_لبيبس_نيت_لين_لير_فوروارد": "lpips.lpips.NetLinLayer.forward",
    "لبيبس_لبيبس_وبسامبل": "lpips.lpips.upsample",
    "لبيبس_نب_2_تينسور": "lpips.np2tensor",
    "لبيبس_نورماليز_تينسور": "lpips.normalize_tensor",
    "لبيبس_يم_2_تينسور": "lpips.im2tensor",
}

LPIPS_CONSTS = {
}

IMPORT_MODULES = ['lpips', 'lpips.lpips', 'lpips.pretrained_networks', 'lpips.trainer']
IMPORT_CHECK = r"(?<![\w.])(?:lpips)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LPIPS_HELP = [
    "# lpips - مكتبة lpips للغة APL",
]

_LPIPS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _lpips_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LPIPS_CONSTS:
        return LPIPS_CONSTS[word]
    if word in LPIPS_FUNCS:
        return LPIPS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LPIPS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LPIPS_TOKEN.sub(_lpips_replace, text)
