"""مولّد تلقائياً — مكتبة 2captcha_python لـ APL.

مكتبة twocaptcha للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية twocaptcha، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

2CAPTCHA_PYTHON_FUNCS = {
    "توكابتشا_ابي_ابي_كلينت": "twocaptcha.api.ApiClient",
    "توكابتشا_ابي_ابي_كلينت_ريس": "twocaptcha.api.ApiClient.res",
    "توكابتشا_ابي_ابي_كلينت_ين": "twocaptcha.api.ApiClient.in_",
    "توكابتشا_اسينك_ابي_اسينك_ابي_كلينت": "twocaptcha.async_api.AsyncApiClient",
    "توكابتشا_اسينك_ابي_اسينك_ابي_كلينت_ريس": "twocaptcha.async_api.AsyncApiClient.res",
    "توكابتشا_اسينك_ابي_اسينك_ابي_كلينت_ين": "twocaptcha.async_api.AsyncApiClient.in_",
    "توكابتشا_اسينك_سولفير_اسينك_تو_كابتشا": "twocaptcha.async_solver.AsyncTwoCaptcha",
    "توكابتشا_اسينك_سولفير_اسينك_تو_كابتشا_اتب_كابتشا": "twocaptcha.async_solver.AsyncTwoCaptcha.atb_captcha",
    "توكابتشا_اسينك_سولفير_اسينك_تو_كابتشا_افتراضي_بارامس": "twocaptcha.async_solver.AsyncTwoCaptcha.default_params",
    "توكابتشا_اسينك_سولفير_اسينك_تو_كابتشا_التشا": "twocaptcha.async_solver.AsyncTwoCaptcha.altcha",
    "توكابتشا_اسينك_سولفير_اسينك_تو_كابتشا_اليبابا": "twocaptcha.async_solver.AsyncTwoCaptcha.alibaba",
    "توكابتشا_اسينك_سولفير_اسينك_تو_كابتشا_امازون_واف": "twocaptcha.async_solver.AsyncTwoCaptcha.amazon_waf",
    "توكابتشا_اسينك_سولفير_اسينك_تو_كابتشا_انتظار_نتيجة": "twocaptcha.async_solver.AsyncTwoCaptcha.wait_result",
    "توكابتشا_اسينك_سولفير_اسينك_تو_كابتشا_اوديو": "twocaptcha.async_solver.AsyncTwoCaptcha.audio",
    "توكابتشا_اسينك_سولفير_اسينك_تو_كابتشا_باسيليسك": "twocaptcha.async_solver.AsyncTwoCaptcha.basilisk",
    "توكابتشا_اسينك_سولفير_اسينك_تو_كابتشا_بالانك": "twocaptcha.async_solver.AsyncTwoCaptcha.balance",
    "توكابتشا_اسينك_سولفير_اسينك_تو_كابتشا_بروسوبو": "twocaptcha.async_solver.AsyncTwoCaptcha.prosopo",
    "توكابتشا_اسينك_سولفير_اسينك_تو_كابتشا_بينانك": "twocaptcha.async_solver.AsyncTwoCaptcha.binance",
    "توكابتشا_اسينك_سولفير_اسينك_تو_كابتشا_تسبد": "twocaptcha.async_solver.AsyncTwoCaptcha.tspd",
    "توكابتشا_اسينك_سولفير_اسينك_تو_كابتشا_تشيك_هينت_يمج": "twocaptcha.async_solver.AsyncTwoCaptcha.check_hint_img",
    "توكابتشا_اسينك_سولفير_اسينك_تو_كابتشا_تورنستيل": "twocaptcha.async_solver.AsyncTwoCaptcha.turnstile",
    "توكابتشا_اسينك_سولفير_اسينك_تو_كابتشا_تيمو": "twocaptcha.async_solver.AsyncTwoCaptcha.temu",
    "توكابتشا_اسينك_سولفير_اسينك_تو_كابتشا_تينسينت": "twocaptcha.async_solver.AsyncTwoCaptcha.tencent",
    "توكابتشا_اسينك_سولفير_اسينك_تو_كابتشا_جريد": "twocaptcha.async_solver.AsyncTwoCaptcha.grid",
    "توكابتشا_اسينك_سولفير_اسينك_تو_كابتشا_جلب_ميثود": "twocaptcha.async_solver.AsyncTwoCaptcha.get_method",
    "توكابتشا_اسينك_سولفير_اسينك_تو_كابتشا_جلب_نتيجة": "twocaptcha.async_solver.AsyncTwoCaptcha.get_result",
    "توكابتشا_اسينك_سولفير_اسينك_تو_كابتشا_جيتيست": "twocaptcha.async_solver.AsyncTwoCaptcha.geetest",
    "توكابتشا_اسينك_سولفير_اسينك_تو_كابتشا_جيتيست_ف_4": "twocaptcha.async_solver.AsyncTwoCaptcha.geetest_v4",
    "توكابتشا_اسينك_سولفير_اسينك_تو_كابتشا_داتادوم": "twocaptcha.async_solver.AsyncTwoCaptcha.datadome",
    "توكابتشا_اسينك_سولفير_اسينك_تو_كابتشا_دراج_اند_أسقط": "twocaptcha.async_solver.AsyncTwoCaptcha.drag_and_drop",
    "توكابتشا_اسينك_سولفير_اسينك_تو_كابتشا_دوّر": "twocaptcha.async_solver.AsyncTwoCaptcha.rotate",
    "توكابتشا_اسينك_سولفير_اسينك_تو_كابتشا_ريبورت": "twocaptcha.async_solver.AsyncTwoCaptcha.report",
    "توكابتشا_اسينك_سولفير_اسينك_تو_كابتشا_ريكابتشا": "twocaptcha.async_solver.AsyncTwoCaptcha.recaptcha",
    "توكابتشا_اسينك_سولفير_اسينك_تو_كابتشا_رينام_بارامس": "twocaptcha.async_solver.AsyncTwoCaptcha.rename_params",
    "توكابتشا_اسينك_سولفير_اسينك_تو_كابتشا_سولف": "twocaptcha.async_solver.AsyncTwoCaptcha.solve",
    "توكابتشا_اسينك_سولفير_اسينك_تو_كابتشا_سيبيرسيارا": "twocaptcha.async_solver.AsyncTwoCaptcha.cybersiara",
    "توكابتشا_اسينك_سولفير_اسينك_تو_كابتشا_سيند": "twocaptcha.async_solver.AsyncTwoCaptcha.send",
    "توكابتشا_اسينك_سولفير_اسينك_تو_كابتشا_فريندلي_كابتشا": "twocaptcha.async_solver.AsyncTwoCaptcha.friendly_captcha",
    "توكابتشا_اسينك_سولفير_اسينك_تو_كابتشا_فكابتشا": "twocaptcha.async_solver.AsyncTwoCaptcha.vkcaptcha",
    "توكابتشا_اسينك_سولفير_اسينك_تو_كابتشا_فكيماج": "twocaptcha.async_solver.AsyncTwoCaptcha.vkimage",
    "توكابتشا_اسينك_سولفير_اسينك_تو_كابتشا_فونكابتشا": "twocaptcha.async_solver.AsyncTwoCaptcha.funcaptcha",
    "توكابتشا_اسينك_سولفير_اسينك_تو_كابتشا_كابتشافوكس": "twocaptcha.async_solver.AsyncTwoCaptcha.captchafox",
    "توكابتشا_اسينك_سولفير_اسينك_تو_كابتشا_كابي": "twocaptcha.async_solver.AsyncTwoCaptcha.capy",
    "توكابتشا_اسينك_سولفير_اسينك_تو_كابتشا_كانفاس": "twocaptcha.async_solver.AsyncTwoCaptcha.canvas",
    "توكابتشا_اسينك_سولفير_اسينك_تو_كابتشا_كوتكابتشا": "twocaptcha.async_solver.AsyncTwoCaptcha.cutcaptcha",
    "توكابتشا_اسينك_سولفير_اسينك_تو_كابتشا_كورديناتيس": "twocaptcha.async_solver.AsyncTwoCaptcha.coordinates",
    "توكابتشا_اسينك_سولفير_اسينك_تو_كابتشا_كيكابتشا": "twocaptcha.async_solver.AsyncTwoCaptcha.keycaptcha",
    "توكابتشا_اسينك_سولفير_اسينك_تو_كابتشا_ليمين": "twocaptcha.async_solver.AsyncTwoCaptcha.lemin",
    "توكابتشا_اسينك_سولفير_اسينك_تو_كابتشا_متكابتشا": "twocaptcha.async_solver.AsyncTwoCaptcha.mtcaptcha",
    "توكابتشا_اسينك_سولفير_اسينك_تو_كابتشا_نص": "twocaptcha.async_solver.AsyncTwoCaptcha.text",
    "توكابتشا_اسينك_سولفير_اسينك_تو_كابتشا_نورمال": "twocaptcha.async_solver.AsyncTwoCaptcha.normal",
    "توكابتشا_اسينك_سولفير_اسينك_تو_كابتشا_هكابتشا": "twocaptcha.async_solver.AsyncTwoCaptcha.hcaptcha",
    "توكابتشا_اسينك_سولفير_اسينك_تو_كابتشا_هونت": "twocaptcha.async_solver.AsyncTwoCaptcha.hunt",
    "توكابتشا_اسينك_سولفير_اسينك_تو_كابتشا_يانديكس_سمارت": "twocaptcha.async_solver.AsyncTwoCaptcha.yandex_smart",
    "توكابتشا_اسينك_سولفير_اسينك_تو_كابتشا_يدون": "twocaptcha.async_solver.AsyncTwoCaptcha.yidun",
    "توكابتشا_اسينك_سولفير_اسينك_تو_كابتشا_يكستراكت_فيليس": "twocaptcha.async_solver.AsyncTwoCaptcha.extract_files",
    "توكابتشا_اسينك_سولفير_اسينك_تو_كابتشا_يمبيرفا": "twocaptcha.async_solver.AsyncTwoCaptcha.imperva",
    "توكابتشا_سولفير_تو_كابتشا": "twocaptcha.solver.TwoCaptcha",
    "توكابتشا_سولفير_تو_كابتشا_اتب_كابتشا": "twocaptcha.solver.TwoCaptcha.atb_captcha",
    "توكابتشا_سولفير_تو_كابتشا_افتراضي_بارامس": "twocaptcha.solver.TwoCaptcha.default_params",
    "توكابتشا_سولفير_تو_كابتشا_التشا": "twocaptcha.solver.TwoCaptcha.altcha",
    "توكابتشا_سولفير_تو_كابتشا_اليبابا": "twocaptcha.solver.TwoCaptcha.alibaba",
    "توكابتشا_سولفير_تو_كابتشا_امازون_واف": "twocaptcha.solver.TwoCaptcha.amazon_waf",
    "توكابتشا_سولفير_تو_كابتشا_انتظار_نتيجة": "twocaptcha.solver.TwoCaptcha.wait_result",
    "توكابتشا_سولفير_تو_كابتشا_اوديو": "twocaptcha.solver.TwoCaptcha.audio",
    "توكابتشا_سولفير_تو_كابتشا_باسيليسك": "twocaptcha.solver.TwoCaptcha.basilisk",
    "توكابتشا_سولفير_تو_كابتشا_بالانك": "twocaptcha.solver.TwoCaptcha.balance",
    "توكابتشا_سولفير_تو_كابتشا_بروسوبو": "twocaptcha.solver.TwoCaptcha.prosopo",
    "توكابتشا_سولفير_تو_كابتشا_بينانك": "twocaptcha.solver.TwoCaptcha.binance",
    "توكابتشا_سولفير_تو_كابتشا_تسبد": "twocaptcha.solver.TwoCaptcha.tspd",
    "توكابتشا_سولفير_تو_كابتشا_تشيك_هينت_يمج": "twocaptcha.solver.TwoCaptcha.check_hint_img",
    "توكابتشا_سولفير_تو_كابتشا_تورنستيل": "twocaptcha.solver.TwoCaptcha.turnstile",
    "توكابتشا_سولفير_تو_كابتشا_تيمو": "twocaptcha.solver.TwoCaptcha.temu",
    "توكابتشا_سولفير_تو_كابتشا_تينسينت": "twocaptcha.solver.TwoCaptcha.tencent",
    "توكابتشا_سولفير_تو_كابتشا_جريد": "twocaptcha.solver.TwoCaptcha.grid",
    "توكابتشا_سولفير_تو_كابتشا_جلب_ميثود": "twocaptcha.solver.TwoCaptcha.get_method",
    "توكابتشا_سولفير_تو_كابتشا_جلب_نتيجة": "twocaptcha.solver.TwoCaptcha.get_result",
    "توكابتشا_سولفير_تو_كابتشا_جيتيست": "twocaptcha.solver.TwoCaptcha.geetest",
    "توكابتشا_سولفير_تو_كابتشا_جيتيست_ف_4": "twocaptcha.solver.TwoCaptcha.geetest_v4",
    "توكابتشا_سولفير_تو_كابتشا_داتادوم": "twocaptcha.solver.TwoCaptcha.datadome",
    "توكابتشا_سولفير_تو_كابتشا_دراج_اند_أسقط": "twocaptcha.solver.TwoCaptcha.drag_and_drop",
    "توكابتشا_سولفير_تو_كابتشا_دوّر": "twocaptcha.solver.TwoCaptcha.rotate",
    "توكابتشا_سولفير_تو_كابتشا_ريبورت": "twocaptcha.solver.TwoCaptcha.report",
    "توكابتشا_سولفير_تو_كابتشا_ريكابتشا": "twocaptcha.solver.TwoCaptcha.recaptcha",
    "توكابتشا_سولفير_تو_كابتشا_رينام_بارامس": "twocaptcha.solver.TwoCaptcha.rename_params",
    "توكابتشا_سولفير_تو_كابتشا_سولف": "twocaptcha.solver.TwoCaptcha.solve",
    "توكابتشا_سولفير_تو_كابتشا_سيبيرسيارا": "twocaptcha.solver.TwoCaptcha.cybersiara",
    "توكابتشا_سولفير_تو_كابتشا_سيند": "twocaptcha.solver.TwoCaptcha.send",
    "توكابتشا_سولفير_تو_كابتشا_فريندلي_كابتشا": "twocaptcha.solver.TwoCaptcha.friendly_captcha",
    "توكابتشا_سولفير_تو_كابتشا_فكابتشا": "twocaptcha.solver.TwoCaptcha.vkcaptcha",
    "توكابتشا_سولفير_تو_كابتشا_فكيماج": "twocaptcha.solver.TwoCaptcha.vkimage",
    "توكابتشا_سولفير_تو_كابتشا_فونكابتشا": "twocaptcha.solver.TwoCaptcha.funcaptcha",
    "توكابتشا_سولفير_تو_كابتشا_كابتشافوكس": "twocaptcha.solver.TwoCaptcha.captchafox",
    "توكابتشا_سولفير_تو_كابتشا_كابي": "twocaptcha.solver.TwoCaptcha.capy",
    "توكابتشا_سولفير_تو_كابتشا_كانفاس": "twocaptcha.solver.TwoCaptcha.canvas",
    "توكابتشا_سولفير_تو_كابتشا_كوتكابتشا": "twocaptcha.solver.TwoCaptcha.cutcaptcha",
    "توكابتشا_سولفير_تو_كابتشا_كورديناتيس": "twocaptcha.solver.TwoCaptcha.coordinates",
    "توكابتشا_سولفير_تو_كابتشا_كيكابتشا": "twocaptcha.solver.TwoCaptcha.keycaptcha",
    "توكابتشا_سولفير_تو_كابتشا_ليمين": "twocaptcha.solver.TwoCaptcha.lemin",
    "توكابتشا_سولفير_تو_كابتشا_متكابتشا": "twocaptcha.solver.TwoCaptcha.mtcaptcha",
    "توكابتشا_سولفير_تو_كابتشا_نص": "twocaptcha.solver.TwoCaptcha.text",
    "توكابتشا_سولفير_تو_كابتشا_نورمال": "twocaptcha.solver.TwoCaptcha.normal",
    "توكابتشا_سولفير_تو_كابتشا_هكابتشا": "twocaptcha.solver.TwoCaptcha.hcaptcha",
    "توكابتشا_سولفير_تو_كابتشا_هونت": "twocaptcha.solver.TwoCaptcha.hunt",
    "توكابتشا_سولفير_تو_كابتشا_يانديكس_سمارت": "twocaptcha.solver.TwoCaptcha.yandex_smart",
    "توكابتشا_سولفير_تو_كابتشا_يدون": "twocaptcha.solver.TwoCaptcha.yidun",
    "توكابتشا_سولفير_تو_كابتشا_يكستراكت_فيليس": "twocaptcha.solver.TwoCaptcha.extract_files",
    "توكابتشا_سولفير_تو_كابتشا_يمبيرفا": "twocaptcha.solver.TwoCaptcha.imperva",
    "توكابتشا_يكسيبتيونس_ابي_ابي_استثناء": "twocaptcha.exceptions.api.ApiException",
    "توكابتشا_يكسيبتيونس_ابي_نيتورك_استثناء": "twocaptcha.exceptions.api.NetworkException",
    "توكابتشا_يكسيبتيونس_سولفير_ابي_استثناء": "twocaptcha.exceptions.solver.ApiException",
    "توكابتشا_يكسيبتيونس_سولفير_سولفير_يكسيبتيونس": "twocaptcha.exceptions.solver.SolverExceptions",
    "توكابتشا_يكسيبتيونس_سولفير_فاليداتيون_استثناء": "twocaptcha.exceptions.solver.ValidationException",
    "توكابتشا_يكسيبتيونس_سولفير_مهلة_استثناء": "twocaptcha.exceptions.solver.TimeoutException",
    "توكابتشا_يكسيبتيونس_سولفير_نيتورك_استثناء": "twocaptcha.exceptions.solver.NetworkException",
}

2CAPTCHA_PYTHON_CONSTS = {
}

IMPORT_MODULES = ['twocaptcha', 'twocaptcha.api', 'twocaptcha.async_api', 'twocaptcha.async_solver', 'twocaptcha.exceptions.api', 'twocaptcha.exceptions.solver', 'twocaptcha.solver']
IMPORT_CHECK = r"(?<![\w.])(?:twocaptcha)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

2CAPTCHA_PYTHON_HELP = [
    "# 2captcha_python - مكتبة twocaptcha للغة APL",
]

_2CAPTCHA_PYTHON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _2captcha_python_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in 2CAPTCHA_PYTHON_CONSTS:
        return 2CAPTCHA_PYTHON_CONSTS[word]
    if word in 2CAPTCHA_PYTHON_FUNCS:
        return 2CAPTCHA_PYTHON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def 2CAPTCHA_PYTHON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _2CAPTCHA_PYTHON_TOKEN.sub(_2captcha_python_replace, text)
