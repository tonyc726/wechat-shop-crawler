# 获取商品列表

> https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/shop/api_getproductlist.html

**文档路径**: API 接口 > 商品管理 > 获取商品列表

---

API 接口 / 商品管理 / 获取商品列表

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

API 接口 /商品管理 /获取商品列表 /

# [#](#获取商品列表) 获取商品列表

[调试诊断](https://developers.weixin.qq.com/console/devtools/debug?utm_source=api_tools)

> 接口应在服务器端调用，不可在前端（小程序、网页、APP等）直接调用，具体可参考[接口调用指南](https://developers.weixin.qq.com/doc/oplatform/developers/dev/guide.html)

接口英文名：getproductlist

可通过该接口获取微信小店的商品列表

## [#](#_1-调用方式) 1. 调用方式

### [#](#HTTPS-调用) HTTPS 调用

```language-bash
POST https://api.weixin.qq.com/channels/ec/product/list/get?access\_token=ACCESS\_TOKEN
```

### [#](#云调用) 云调用

- 调用方法：channels.ec.product.list.get
- 出入参和 HTTPS 调用相同，调用方式可查看 [云调用](https://developers.weixin.qq.com/doc/oplatform/developers/dev/cloudCall.html) 说明文档

### [#](#第三方调用) 第三方调用

- 本接口支持第三方平台代微信小店商家调用。[第三方服务商调用模式介绍](../../../dev_before/third_party_platforms)
- 该接口所属的权限集 id 为：129
- 服务商获得其中之一权限集授权后，可通过使用 [authorizer_access_token](https://developers.weixin.qq.com/doc/oplatform/developers/dev/AuthorizerAccessToken.html) 代微信小店商家进行调用，具体可查看 [第三方调用](https://developers.weixin.qq.com/doc/oplatform/Third-party_Platforms/2.0/api/Before_Develop/call_interface.html) 说明文档。

## [#](#_2-请求参数) 2. 请求参数

### [#](#查询参数-Query-String-parameters) 查询参数 `Query String parameters`

| 参数名       | 类型   | 必填 | 示例         | 说明                                                                                      |
| ------------ | ------ | ---- | ------------ | ----------------------------------------------------------------------------------------- |
| access_token | string | 是   | ACCESS_TOKEN | 接口调用凭证，可使用access_token（微信小店商家）、authorizer_access_token（服务商代调用） |

### [#](#请求体-Request-Payload) 请求体 `Request Payload`

| 参数名    | 类型   | 必填 | 说明                                                                                           | 枚举   |
| --------- | ------ | ---- | ---------------------------------------------------------------------------------------------- | ------ |
| status    | number | 否   | 商品状态，不填默认拉全部商品（不包含从未上架的草稿和回收站商品）                               | 枚举值 |
| page_size | number | 是   | 每页数量（默认10，不超过30）                                                                   | -      |
| next_key  | string | 否   | 由上次请求返回，记录翻页的上下文。传入时会从上次返回的结果往后翻一页，不传默认获取第一页数据。 | -      |

## [#](#_3-返回参数) 3. 返回参数

### [#](#返回体-Response-Payload) 返回体 `Response Payload`

| 参数名      | 类型   | 说明                             |
| ----------- | ------ | -------------------------------- |
| errcode     | number | 错误码                           |
| errmsg      | string | 错误信息                         |
| product_ids | array  | 商品id列表                       |
| next_key    | string | 本次翻页的上下文，用于请求下一页 |
| total_num   | number | 商品总数                         |

## [#](#_4-枚举信息) 4. 枚举信息

#### [#](#Body-status-Enum) Body.status `Enum`

商品状态，不填默认拉全部商品（不包含从未上架的草稿和回收站商品）

| 枚举值 | 描述                             |
| ------ | -------------------------------- |
| 0      | 初始值                           |
| 5      | 上架                             |
| 6      | 回收站                           |
| 9      | 彻底删除，商品无法再进行任何操作 |
| 11     | 自主下架                         |
| 13     | 违规下架/风控系统下架            |
| 14     | 保证金不足下架                   |
| 15     | 品牌过期下架                     |
| 20     | 商品被封禁                       |

## [#](#_5-注意事项) 5. 注意事项

本接口无特殊注意事项

## [#](#_6-代码示例) 6. 代码示例

请求示例

```language-json
{
"status": 5,
"page\_size": 10,
"next\_key": "THE\_NEXT\_KEY"
}
```

返回示例

```language-json
{
"errcode": 0,
"errmsg": "ok",
"product\_ids": [
"1234567001",
"1234567002",
"1234567003",
"1234567004",
"1234567005",
"1234567006",
"1234567007",
"1234567008",
"1234567009",
"1234567010"
],
"next\_key": "THE\_NEXT\_KEY\_NEW",
"total\_num": 100
}
```

## [#](#_7-错误码) 7. 错误码

以下是本接口的错误码列表，其他错误码可参考 [通用错误码](../../../dev_before/commErrCode)；调用接口遇到报错，可使用官方提供的 [API 诊断工具](https://developers.weixin.qq.com/console/devtools/debug?utm_source=api_errcode) 辅助定位和分析问题。

| 错误码   | 错误描述                                |
| -------- | --------------------------------------- |
| 10020050 | 无权限调用该api，请开发者获取权限后再试 |
| 10020051 | 参数有误，请开发者按照文档传参          |
| 10020177 | 店铺没有权限调用该接口                  |

## [#](#_8-适用范围) 8. 适用范围

本接口支持「微信小店」账号类型调用。其他账号类型如无特殊说明，均不可调用。

![](https://res8.wxqcloud.qq.com.cn/wxdoc/56617deb-b17d-4cf1-bccd-71d2c41ccc76.svg)接口变更日志（1条）

2025 年 11 月 19 日

增加了错误码10020177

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

- 4. 枚举信息

- 5. 注意事项

- 6. 代码示例

- 7. 错误码

- 8. 适用范围

- 复制
- 问题反馈

[反馈](javascript:;)
