# 获取带货数据概览

> https://developers.weixin.qq.com/doc/store/shop/API/compass/api_getshopfinderoverall.html

**文档路径**: API 接口 > 罗盘商家版 > 获取带货数据概览

---

API 接口 / 罗盘商家版 / 获取带货数据概览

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

API 接口 /罗盘商家版 /获取带货数据概览 /

# [#](#获取带货数据概览) 获取带货数据概览

[调试诊断](https://developers.weixin.qq.com/console/devtools/debug?utm_source=api_tools)

> 接口应在服务器端调用，不可在前端（小程序、网页、APP等）直接调用，具体可参考[接口调用指南](https://developers.weixin.qq.com/doc/oplatform/developers/dev/guide.html)

接口英文名：getshopfinderoverall

通过该接口可获取带货数据概览。

## [#](#_1-调用方式) 1. 调用方式

### [#](#HTTPS-调用) HTTPS 调用

```language-bash
POST https://api.weixin.qq.com/channels/ec/compass/shop/finder/overall/get?access\_token=ACCESS\_TOKEN
```

### [#](#云调用) 云调用

- 本接口不支持云调用

### [#](#第三方调用) 第三方调用

- 本接口支持第三方平台代微信小店商家调用。[第三方服务商调用模式介绍](../../dev_before/third_party_platforms)
- 该接口所属的权限集 id 为：175
- 服务商获得其中之一权限集授权后，可通过使用 [authorizer_access_token](https://developers.weixin.qq.com/doc/oplatform/developers/dev/AuthorizerAccessToken.html) 代微信小店商家进行调用，具体可查看 [第三方调用](https://developers.weixin.qq.com/doc/oplatform/Third-party_Platforms/2.0/api/Before_Develop/call_interface.html) 说明文档。

## [#](#_2-请求参数) 2. 请求参数

### [#](#查询参数-Query-String-parameters) 查询参数 `Query String parameters`

| 参数名       | 类型   | 必填 | 示例         | 说明                                                                                      |
| ------------ | ------ | ---- | ------------ | ----------------------------------------------------------------------------------------- |
| access_token | string | 是   | ACCESS_TOKEN | 接口调用凭证，可使用access_token（微信小店商家）、authorizer_access_token（服务商代调用） |

### [#](#请求体-Request-Payload) 请求体 `Request Payload`

| 参数名 | 类型   | 必填 | 说明               |
| ------ | ------ | ---- | ------------------ |
| ds     | string | 是   | 日期，格式YYYYMMDD |

## [#](#_3-返回参数) 3. 返回参数

### [#](#返回体-Response-Payload) 返回体 `Response Payload`

| 参数名  | 类型   | 示例 | 说明     |
| ------- | ------ | ---- | -------- |
| errcode | number | 0    | 错误码   |
| errmsg  | string | ok   | 错误信息 |
| data    | object |      | 带货数据 |

### [#](#Res-data-Object-Payload) Res.data `Object Payload`

带货数据

| 参数名                | 类型   | 说明             |
| --------------------- | ------ | ---------------- |
| pay_gmv               | number | 成交金额，单位分 |
| pay_sales_finder_cnt  | number | 动销达人数       |
| pay_product_id_cnt    | number | 动销商品数       |
| click_to_pay_uv_ratio | number | 点击-成交转化率  |

## [#](#_4-注意事项) 4. 注意事项

本接口无特殊注意事项

## [#](#_5-代码示例) 5. 代码示例

请求示例

```language-json
{
"ds": "20240520"
}
```

返回示例

```language-json
{
"errcode": 0,
"errmsg": "ok",
"data": {
"pay\_gmv": "0",
"pay\_sales\_finder\_cnt": "0",
"pay\_product\_id\_cnt": "0",
"click\_to\_pay\_uv\_ratio": 0.0
}
}
```

## [#](#_6-错误码) 6. 错误码

以下是本接口的错误码列表，其他错误码可参考 [通用错误码](../../dev_before/commErrCode)；调用接口遇到报错，可使用官方提供的 [API 诊断工具](https://developers.weixin.qq.com/console/devtools/debug?utm_source=api_errcode) 辅助定位和分析问题。

| 错误码   | 错误描述             |
| -------- | -------------------- |
| 10021069 | 请求参数日期格式有误 |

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
  - data

- 4. 注意事项

- 5. 代码示例

- 6. 错误码

- 7. 适用范围

- 复制
- 问题反馈

[反馈](javascript:;)
