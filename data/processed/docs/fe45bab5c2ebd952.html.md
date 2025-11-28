# 静默关联时获取小程序会员信息

> https://developers.weixin.qq.com/doc/store/shop/notify/wxa_callback/channels_ec_vip_user_info_get.html

**文档路径**: 事件通知 > 小程序会员服务 > 静默关联时获取小程序会员信息

---

事件通知 / 小程序会员服务 / 静默关联时获取小程序会员信息

- [微信小店](/doc/store/shop/)
- [联盟带货机构](/doc/store/leagueheadsupplier/)
- [带货助手](/doc/store/talent/)
- [供货商](/doc/store/supplier/)

[中文](javascript:;)

- ![](https://res.wx.qq.com/t/components/icons/base/translate_regular.svg)

中文

EN

取消

- [微信小店](javascript:;)

事件通知 /小程序会员服务 /静默关联时获取小程序会员信息 /

# [#](#静默关联时获取小程序会员信息) 静默关联时获取小程序会员信息

### [#](#接口说明) 接口说明

- 在用户尝试关联会员时，将通知商家，商家需要在小程序上线该接口，并实时回调。如果该用户已经在小程序入会，本次关联行为无需跳转小程序，会直接在小店完成。
- **微信开放平台CallBack回调机制说明：**[消息推送](https://developers.weixin.qq.com/miniprogram/dev/framework/server-ability/message-push.html)

相关 API 接口：

- [新增小程序会员信息](../../API/wxamember/wxa/api_v3_wxa_adduserinfo)
- [更新小程序会员信息](../../API/wxamember/wxa/api_v3_wxa_updateuserinfo)
- [获取小程序会员信息](../../API/wxamember/wxa/api_v3_wxa_getuserinfo)
- [获取小程序会员列表](../../API/wxamember/wxa/api_v3_wxa_getuserlist)
- [删除小程序会员信息](../../API/wxamember/wxa/api_v3_wxa_deluserinfo)
- [获取小程序已关联小店列表](../../API/wxamember/wxa/api_v3_wxa_getshoplist)

### [#](#请求参数说明) 请求参数说明

| 参数            | 类型   | 是否必填 | 描述                                                |
| --------------- | ------ | -------- | --------------------------------------------------- |
| ToUserName      | string | 是       | 小程序UserName                                      |
| FromUserName    | string | 是       | 小程序用户OpenID                                    |
| CreateTime      | number | 是       | 事件时间,Unix时间戳                                 |
| MsgType         | string | 是       | 消息类型,固定为 event                               |
| Event           | string | 是       | 事件类型,本接口固定为 channels_ec_vip_user_info_get |
| info.shop_appid | string | 是       | 店铺appid                                           |

### [#](#请求参数示例) 请求参数示例

_具体取决于你配置的数据格式（JSON或XML）_

```language-json
{
"ToUserName": "gh\_\*",
"FromUserName": "OPENID",
"CreateTime": 1662480000,
"MsgType": "event",
"Event": "channels\_ec\_vip\_user\_info\_get",
"info": {
"shop\_appid": "shop\_appid"
}
}
```

### [#](#返回参数说明) 返回参数说明

| 参数              | 类型   | 是否必填 | 描述                                                                                            |
| ----------------- | ------ | -------- | ----------------------------------------------------------------------------------------------- |
| errcode           | number | 是       | 错误码                                                                                          |
| errmsg            | string | 是       | 错误信息                                                                                        |
| info.is_vip       | bool   | 是       | 是否为会员，true为是，false为否。当返回true时，本次关联会走静默关联，无需用户跳转小程序进行确认 |
| info.identity     | string | 是       | is_vip为true时，需填写小程序定义的用户会员身份                                                  |
| info.outer_userid | string | 否       | is_vip为true时，可填写小程序定义的用户会员id                                                    |

### [#](#返回参数示例) 返回参数示例

_具体取决于你配置的数据格式（JSON或XML）_

```language-json
{
"errcode": 0,
"errmsg": "ok",
"info": {
"is\_vip": true,
"identity": "Lv.1",
"outer\_userid": "outer\_userid"
}
}
```

The translations are provided by WeChat Translation and are for reference only. In case of any inconsistency and discrepancy between the Chinese version and the English version, the Chinese version shall prevail.Incorrect translation. [Tap to report.](javascript:;)

- 复制
- 问题反馈

[反馈](javascript:;)
