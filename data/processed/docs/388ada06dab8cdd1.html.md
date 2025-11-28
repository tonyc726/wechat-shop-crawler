# 获取小程序会员列表

> https://developers.weixin.qq.com/doc/store/shop/API/wxamember/wxa/api_v3_wxa_getuserlist.html

**文档路径**: API 接口 > 小程序会员服务 > 小程序相关 > 获取小程序会员列表

---

API 接口 / 小程序会员服务 / 小程序相关 / 获取小程序会员列表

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

API 接口 /小程序会员服务 /小程序相关 /获取小程序会员列表 /

# [#](#获取小程序会员列表) 获取小程序会员列表

[调试诊断](https://developers.weixin.qq.com/console/devtools/debug?utm_source=api_tools)

> 接口应在服务器端调用，不可在前端（小程序、网页、APP等）直接调用，具体可参考[接口调用指南](https://developers.weixin.qq.com/doc/oplatform/developers/dev/guide.html)

接口英文名：v3_wxa_getuserlist

通过该接口可获取小程序的会员列表。

**注意：小程序API 请使用小程序身份，即小程序的access_token调用**

相关事件通知：

- [静默关联时获取小程序会员信息](../../../notify/wxa_callback/channels_ec_vip_user_info_get)
- [用户静默关联小店会员通知](../../../notify/wxa_callback/channels_ec_vip_user_auto_add)
- [用户进入下单页获取默认会员权益](../../../notify/wxa_callback/channels_ec_gen_order_info_init)
- [用户下单使用会员权益](../../../notify/wxa_callback/channels_ec_order_use_vip_discount)
- [用户取消使用会员权益](../../../notify/wxa_callback/channels_ec_order_unuse_vip_discount)

## [#](#_1-调用方式) 1. 调用方式

### [#](#HTTPS-调用) HTTPS 调用

```language-bash
POST https://api.weixin.qq.com/wxa/vip/user/list/get?access\_token=ACCESS\_TOKEN
```

### [#](#云调用) 云调用

- 本接口不支持云调用

### [#](#第三方调用) 第三方调用

- 本接口支持第三方平台代微信小店商家调用。[第三方服务商调用模式介绍](../../../dev_before/third_party_platforms)
- 该接口所属的权限集 id 为：185
- 服务商获得其中之一权限集授权后，可通过使用 [authorizer_access_token](https://developers.weixin.qq.com/doc/oplatform/developers/dev/AuthorizerAccessToken.html) 代微信小店商家进行调用，具体可查看 [第三方调用](https://developers.weixin.qq.com/doc/oplatform/Third-party_Platforms/2.0/api/Before_Develop/call_interface.html) 说明文档。

## [#](#_2-请求参数) 2. 请求参数

### [#](#查询参数-Query-String-parameters) 查询参数 `Query String parameters`

| 参数名       | 类型   | 必填 | 示例         | 说明                                                                                      |
| ------------ | ------ | ---- | ------------ | ----------------------------------------------------------------------------------------- |
| access_token | string | 是   | ACCESS_TOKEN | 接口调用凭证，可使用access_token（微信小店商家）、authorizer_access_token（服务商代调用） |

### [#](#请求体-Request-Payload) 请求体 `Request Payload`

| 参数名 | 类型   | 必填 | 说明         |
| ------ | ------ | ---- | ------------ |
| offset | number | 是   | 偏移量       |
| limit  | number | 是   | 本次读取数量 |

## [#](#_3-返回参数) 3. 返回参数

### [#](#返回体-Response-Payload) 返回体 `Response Payload`

| 参数名  | 类型     | 说明           |
| ------- | -------- | -------------- |
| errcode | number   | 错误码         |
| errmsg  | string   | 错误信息       |
| list    | objarray | 小程序会员列表 |

### [#](#Res-list-Array-Object-Payload) Res.list(Array) `Object Payload`

小程序会员列表

| 参数名             | 类型   | 说明                        |
| ------------------ | ------ | --------------------------- |
| identity           | string | 小程序定义的用户会员身份    |
| outer_userid       | string | 小程序定义的用户会员id      |
| wxa_openid         | string | 小程序用户openid            |
| related_shop_appid | array  | 用户已绑定的小店 appid 列表 |

## [#](#_4-注意事项) 4. 注意事项

本接口无特殊注意事项

## [#](#_5-代码示例) 5. 代码示例

请求示例

```language-json
{
"offset": 0,
"limit": 0
}
```

返回示例

```language-json
{
"errcode": 0,
"errmsg": "ok",
"list": [
{
"wxa\_openid": "wxa\_openid",
"identity": "Lv.1",
"out\_userid": "outer\_userid",
"related\_shop\_appid": ["shop\_appid1","shop\_appid2"]
}
]
}
```

## [#](#_6-错误码) 6. 错误码

以下是本接口的错误码列表，其他错误码可参考 [通用错误码](../../../dev_before/commErrCode)；调用接口遇到报错，可使用官方提供的 [API 诊断工具](https://developers.weixin.qq.com/console/devtools/debug?utm_source=api_errcode) 辅助定位和分析问题。

| 错误码 | 错误描述 |
| ------ | -------- |
| 1      | 参数异常 |

## [#](#_7-适用范围) 7. 适用范围

本接口支持「小程序」账号类型调用。其他账号类型如无特殊说明，均不可调用。

The translations are provided by WeChat Translation and are for reference only. In case of any inconsistency and discrepancy between the Chinese version and the English version, the Chinese version shall prevail.Incorrect translation. [Tap to report.](javascript:;)

- 1. 调用方式
  - HTTPS 调用
  - 云调用
  - 第三方调用

- 2. 请求参数
  - 查询参数
  - 请求体

- 3. 返回参数
  - 返回体
  - list(Array)

- 4. 注意事项

- 5. 代码示例

- 6. 错误码

- 7. 适用范围

- 复制
- 问题反馈

[反馈](javascript:;)
