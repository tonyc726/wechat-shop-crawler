# 获取微信API服务器IP

> https://developers.weixin.qq.com/doc/store/shop/API/apimgnt/api_getapidomainip.html

**文档路径**: API 接口 > 通用 > 获取微信API服务器IP

---

API 接口 / 通用 / 获取微信API服务器IP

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

API 接口 /通用 /获取微信API服务器IP /

# [#](#获取微信API服务器IP) 获取微信API服务器IP

[调试诊断](https://developers.weixin.qq.com/console/devtools/debug?utm_source=api_tools)

> 接口应在服务器端调用，不可在前端（小程序、网页、APP等）直接调用，具体可参考[接口调用指南](https://developers.weixin.qq.com/doc/oplatform/developers/dev/guide.html)

接口英文名：getApiDomainIp

该接口用于获取微信 api 服务器 ip 地址（开发者服务器主动访问 api.weixin.qq.com 的远端地址）

如果开发者基于安全等考虑，需要获知微信服务器的IP地址列表，以便进行相关限制，可以通过该接口获得微信服务器IP地址列表或者IP网段信息。

## [#](#_1-调用方式) 1. 调用方式

### [#](#HTTPS-调用) HTTPS 调用

```language-bash
GET https://api.weixin.qq.com/cgi-bin/get\_api\_domain\_ip?access\_token=ACCESS\_TOKEN
```

### [#](#云调用) 云调用

- 本接口不支持云调用

### [#](#第三方调用) 第三方调用

- 本接口支持第三方平台使用 [component_access_token](https://developers.weixin.qq.com/doc/oplatform/developers/dev/ComponentAccessToken.html) 自己调用，同时还支持代微信小店商家调用。[第三方服务商调用模式介绍](../../dev_before/third_party_platforms)
- 服务商获得任意权限集授权后，即可通过使用 [authorizer_access_token](https://developers.weixin.qq.com/doc/oplatform/developers/dev/AuthorizerAccessToken.html) 代微信小店商家进行调用，具体可查看 [第三方调用](https://developers.weixin.qq.com/doc/oplatform/Third-party_Platforms/2.0/api/Before_Develop/call_interface.html) 说明文档。

## [#](#_2-请求参数) 2. 请求参数

### [#](#查询参数-Query-String-parameters) 查询参数 `Query String parameters`

| 参数名       | 类型   | 必填 | 说明                                                                                                                        |
| ------------ | ------ | ---- | --------------------------------------------------------------------------------------------------------------------------- |
| access_token | string | 是   | 接口调用凭证，可使用access_token（微信小店商家）、component_access_token（服务商）、authorizer_access_token（服务商代调用） |

### [#](#请求体-Request-Payload) 请求体 `Request Payload`

无

## [#](#_3-返回参数) 3. 返回参数

### [#](#返回体-Response-Payload) 返回体 `Response Payload`

| 参数名  | 类型   | 说明                 |
| ------- | ------ | -------------------- |
| ip_list | array  | 微信服务器IP地址列表 |
| errcode | number | 错误码               |
| errmsg  | string | 错误信息             |

## [#](#_4-注意事项) 4. 注意事项

1. 由于出口 IP 及入口 IP 可能存在变动，建议用户每天请求接口1次，以便于及时更新IP列表。为了避免造成单点故障，强烈建议用户不要长期使用旧的 IP 列表作为 `api.weixin.qq.com` 的访问入口。
2. 使用固定IP访问 `api.weixin.qq.com` 时，请开发者注意运营商适配，跨运营商访问可能会存在高峰期丢包问题。
3. 由于出口 IP 及入口 IP 可能存在变动，建议用户每天请求接口 1 次，以便于及时更新 IP 列表。为了避免造成单点故障，强烈建议用户不要长期使用旧的IP列表作为 `api.weixin.qq.com` 的访问入口。

## [#](#_5-代码示例) 5. 代码示例

### [#](#_5-1-成功响应) 5.1 成功响应

请求示例

```language-json
{}
```

返回示例

```language-json
{
"ip\_list": [
"101.89.47.18",
"101.91.34.103"
]
}
```

### [#](#_5-2-错误响应) 5.2 错误响应

请求示例

```language-json
{}
```

返回示例

```language-json
{
"errcode": 40013,
"errmsg": "invalid appid"
}
```

## [#](#_6-错误码) 6. 错误码

以下是本接口的错误码列表，其他错误码可参考 [通用错误码](../../dev_before/commErrCode)；调用接口遇到报错，可使用官方提供的 [API 诊断工具](https://developers.weixin.qq.com/console/devtools/debug?utm_source=api_errcode) 辅助定位和分析问题。

| 错误码 | 错误描述      | 解决方案                                                               |
| ------ | ------------- | ---------------------------------------------------------------------- |
| 40013  | invalid appid | 不合法的 AppID ，请开发者检查 AppID 的正确性，避免异常字符，注意大小写 |

## [#](#_7-适用范围) 7. 适用范围

本接口在不同账号类型下的可调用情况：

| 小程序 | 公众号 | 服务号 | 小游戏 | 微信小店 | 联盟带货机构 | 带货助手 | 小店供货商 | 第三方平台 | 移动应用 | 网站应用 | 视频号助手 | 多端应用 |
| ------ | ------ | ------ | ------ | -------- | ------------ | -------- | ---------- | ---------- | -------- | -------- | ---------- | -------- |
| ✔      | ✔      | ✔      | ✔      | ✔        | ✔            | ✔        | ✔          | 〇         | ✔        | ✔        | ✔          | ✔        |

- ✔：该账号可调用此接口
- 〇：第三方平台可使用 [component_access_token](https://developers.weixin.qq.com/doc/oplatform/developers/dev/ComponentAccessToken.html) 调用，是否支持代微信小店商家调用需看本文档 [调用方式](#apicalltype) 部分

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

- 4. 注意事项

- 5. 代码示例
  - 5.1 成功响应
  - 5.2 错误响应

- 6. 错误码

- 7. 适用范围

- 复制
- 问题反馈

[反馈](javascript:;)
