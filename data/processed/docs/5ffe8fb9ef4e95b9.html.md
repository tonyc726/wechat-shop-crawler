# 获取店铺基本信息

> https://developers.weixin.qq.com/doc/store/shop/API/storemanage/api_mmecapi_basicinfo.html

**文档路径**: API 接口 > 店铺管理 > 获取店铺基本信息

---

API 接口 / 店铺管理 / 获取店铺基本信息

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

API 接口 /店铺管理 /获取店铺基本信息 /

# [#](#获取店铺基本信息) 获取店铺基本信息

[调试诊断](https://developers.weixin.qq.com/console/devtools/debug?utm_source=api_tools)

> 接口应在服务器端调用，不可在前端（小程序、网页、APP等）直接调用，具体可参考[接口调用指南](https://developers.weixin.qq.com/doc/oplatform/developers/dev/guide.html)

接口英文名：mmecapi_basicinfo

通过该接口可获取店铺的基本信息。

## [#](#_1-调用方式) 1. 调用方式

### [#](#HTTPS-调用) HTTPS 调用

```language-bash
GET https://api.weixin.qq.com/channels/ec/basics/info/get?access\_token=ACCESS\_TOKEN
```

### [#](#云调用) 云调用

- 调用方法：channels.ec.basics.info.get
- 出入参和 HTTPS 调用相同，调用方式可查看 [云调用](https://developers.weixin.qq.com/doc/oplatform/developers/dev/cloudCall.html) 说明文档

### [#](#第三方调用) 第三方调用

- 本接口支持第三方平台代微信小店商家调用。[第三方服务商调用模式介绍](../../dev_before/third_party_platforms)
- 该接口所属的权限集 id 为：129、131
- 服务商获得其中之一权限集授权后，可通过使用 [authorizer_access_token](https://developers.weixin.qq.com/doc/oplatform/developers/dev/AuthorizerAccessToken.html) 代微信小店商家进行调用，具体可查看 [第三方调用](https://developers.weixin.qq.com/doc/oplatform/Third-party_Platforms/2.0/api/Before_Develop/call_interface.html) 说明文档。

## [#](#_2-请求参数) 2. 请求参数

### [#](#查询参数-Query-String-parameters) 查询参数 `Query String parameters`

| 参数名       | 类型   | 必填 | 示例         | 说明                                                                                      |
| ------------ | ------ | ---- | ------------ | ----------------------------------------------------------------------------------------- |
| access_token | string | 是   | ACCESS_TOKEN | 接口调用凭证，可使用access_token（微信小店商家）、authorizer_access_token（服务商代调用） |

### [#](#请求体-Request-Payload) 请求体 `Request Payload`

无

## [#](#_3-返回参数) 3. 返回参数

### [#](#返回体-Response-Payload) 返回体 `Response Payload`

| 参数名  | 类型   | 示例    | 说明     |
| ------- | ------ | ------- | -------- |
| errcode | number | 0       | 错误码   |
| errmsg  | string | success | 错误信息 |
| info    | object | -       | 店铺信息 |

### [#](#Res-info-Object-Payload) Res.info `Object Payload`

店铺信息

| 参数名         | 类型      | 说明                                                                    |
| -------------- | --------- | ----------------------------------------------------------------------- |
| nickname       | string    | 店铺名称                                                                |
| headimg_url    | string    | 店铺头像URL                                                             |
| subject_type   | string    | 店铺类型，目前为"企业"或"个体工商户"                                    |
| status         | string    | 店铺状态，目前为"opening"或"open_finished"或"closing"或"close_finished" |
| username       | string    | 店铺原始ID                                                              |
| is_local_life  | number    | 是否本地生活小店                                                        |
| open_timestamp | timestamp | 店铺状态为"open_finished"时，返回开店时间戳                             |

## [#](#_4-注意事项) 4. 注意事项

本接口无特殊注意事项

## [#](#_5-代码示例) 5. 代码示例

请求示例

```language-bash
GET https://api.weixin.qq.com/channels/ec/basics/info/get?access\_token=ACCESS\_TOKEN
```

返回示例

```language-json
{
"errcode": 0,
"errmsg": "ok",
"info": {
"nickname": "NICKNAME",
"headimg\_url": "HEADIMG\_URL",
"subject\_type": "企业",
"status": "opening",
"username": "USERNAME"
}
}
```

## [#](#_6-错误码) 6. 错误码

以下是本接口的错误码列表，其他错误码可参考 [通用错误码](../../dev_before/commErrCode)；调用接口遇到报错，可使用官方提供的 [API 诊断工具](https://developers.weixin.qq.com/console/devtools/debug?utm_source=api_errcode) 辅助定位和分析问题。

| 错误码 | 错误描述          |
| ------ | ----------------- |
| 43001  | 需要使用 HTTP GET |

## [#](#_7-适用范围) 7. 适用范围

本接口支持「微信小店」账号类型调用。其他账号类型如无特殊说明，均不可调用。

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
  - info

- 4. 注意事项

- 5. 代码示例

- 6. 错误码

- 7. 适用范围

- 复制
- 问题反馈

[反馈](javascript:;)
