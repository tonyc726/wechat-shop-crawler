# 查询开通的快递公司列表

> https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/ewaybill/api_ewaybill_getdeliverylist.html

**文档路径**: API 接口 > 物流发货 > 电子面单 > 查询开通的快递公司列表

---

API 接口 / 物流发货 / 电子面单 / 查询开通的快递公司列表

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

API 接口 /物流发货 /电子面单 /查询开通的快递公司列表 /

# [#](#查询开通的快递公司列表) 查询开通的快递公司列表

[调试诊断](https://developers.weixin.qq.com/console/devtools/debug?utm_source=api_tools)

> 接口应在服务器端调用，不可在前端（小程序、网页、APP等）直接调用，具体可参考[接口调用指南](https://developers.weixin.qq.com/doc/oplatform/developers/dev/guide.html)

接口英文名：ewaybill_getdeliverylist

可通过该接口查询商家开通的快递公司列表

相关文档：
[微信小店「电子面单操作」使用指南](https://store.weixin.qq.com/chengzhang/webdoc/wiki/540/8928bda6d81898f4/growth_center_manual_for_store)

## [#](#_1-调用方式) 1. 调用方式

### [#](#HTTPS-调用) HTTPS 调用

```language-bash
POST https://api.weixin.qq.com/channels/ec/logistics/ewaybill/biz/delivery/get?access\_token=ACCESS\_TOKEN
```

### [#](#云调用) 云调用

- 本接口不支持云调用

### [#](#第三方调用) 第三方调用

- 本接口支持第三方平台代微信小店商家调用。[第三方服务商调用模式介绍](../../../dev_before/third_party_platforms)
- 该接口所属的权限集 id 为：130、159、192
- 服务商获得其中之一权限集授权后，可通过使用 [authorizer_access_token](https://developers.weixin.qq.com/doc/oplatform/developers/dev/AuthorizerAccessToken.html) 代微信小店商家进行调用，具体可查看 [第三方调用](https://developers.weixin.qq.com/doc/oplatform/Third-party_Platforms/2.0/api/Before_Develop/call_interface.html) 说明文档。

## [#](#_2-请求参数) 2. 请求参数

### [#](#查询参数-Query-String-parameters) 查询参数 `Query String parameters`

| 参数名       | 类型   | 必填 | 示例         | 说明                                                                                      |
| ------------ | ------ | ---- | ------------ | ----------------------------------------------------------------------------------------- |
| access_token | string | 是   | ACCESS_TOKEN | 接口调用凭证，可使用access_token（微信小店商家）、authorizer_access_token（服务商代调用） |

### [#](#请求体-Request-Payload) 请求体 `Request Payload`

| 参数名 | 类型   | 必填 | 说明                                       |
| ------ | ------ | ---- | ------------------------------------------ |
| status | number | 否   | 状态过滤, 不填则全选，枚举值详情请参考下文 |

## [#](#_3-返回参数) 3. 返回参数

### [#](#返回体-Response-Payload) 返回体 `Response Payload`

| 参数名  | 类型     | 说明                                      |
| ------- | -------- | ----------------------------------------- |
| errcode | number   | 错误码                                    |
| errmsg  | string   | 错误信息                                  |
| shop_id | string   | 店铺id，全局唯一，一个店铺分配一个shop_id |
| list    | objarray | 快递公司列表                              |

### [#](#Res-list-Array-Object-Payload) Res.list(Array) `Object Payload`

快递公司列表

| 参数名        | 类型   | 说明         |
| ------------- | ------ | ------------ |
| delivery_id   | string | 快递公司编码 |
| delivery_name | string | 快递公司名称 |

## [#](#_4-注意事项) 4. 注意事项

**delivery_id快递公司编码**

已经接入小店电子面单功能的快递公司详细信息如下：

| 快递公司名称   | 类型 | delivery_id |
| -------------- | ---- | ----------- |
| 中通           | 加盟 | ZTO         |
| 圆通           | 加盟 | YTO         |
| 韵达           | 加盟 | YUNDA       |
| 极兔           | 加盟 | JTSD        |
| 申通           | 加盟 | STO         |
| 顺丰           | 自营 | SF          |
| 京东           | 自营 | JD          |
| 中国邮政       | 自营 | EMS         |
| 菜鸟速递(丹鸟) | 自营 | CNSD        |
| 德邦快递       | 自营 | DBKD        |
| 顺心捷达       | 加盟 | SXJD        |
| 中通快运       | 加盟 | ZTOKY       |
| 韵达快运       | 加盟 | YDKY        |
| 安能物流       | 加盟 | ANEKY       |
| 百世快运       | 加盟 | BTWL        |
| 跨越速运       | 直营 | KYSY        |
| 壹米滴答       | 加盟 | YMDD        |
| 锐界同城速递   | 直营 | RJTCSD      |
| 宅急送         | 直营 | ZJS         |
| 吉时达         | 加盟 | JSD         |

如需获取支持电子面单的功能的快递公司列表最新数据，可以通过[获取快递公司列表接口](../delivery/api_getdeliverycompanylistnew)查询

**status状态过滤**

| 枚举值 | 描述           |
| ------ | -------------- |
| 1      | 绑定审核中     |
| 2      | 取消绑定审核中 |
| 3      | 已绑定         |
| 4      | 已解除绑定     |
| 5      | 绑定未通过     |
| 6      | 取消绑定未通过 |

## [#](#_5-代码示例) 5. 代码示例

请求示例

```language-json
{
"status":3
}
```

返回示例

```language-json
{
"errcode": 0,
"errmsg": "ok",
"shop\_id": "50xxxxxxxx18",
"list": [
{
"delivery\_id": "JTSD",
"delivery\_name": "极兔速递"
},
{
"delivery\_id": "STO",
"delivery\_name": "申通快递"
},
{
"delivery\_id": "YTO",
"delivery\_name": "圆通速递"
},
{
"delivery\_id": "YUNDA",
"delivery\_name": "韵达速递"
},
{
"delivery\_id": "ZTO",
"delivery\_name": "中通快递"
},
{
"delivery\_id": "SF",
"delivery\_name": "顺丰速运"
},
{
"delivery\_id": "JD",
"delivery\_name": "京东"
},
{
"delivery\_id": "EMS",
"delivery\_name": "中国邮政"
},
{
"delivery\_id": "CNSD",
"delivery\_name": "菜鸟速递(丹鸟)"
},
{
"delivery\_id": "DBKD",
"delivery\_name": "德邦快递"
}
]
}
```

## [#](#_6-错误码) 6. 错误码

以下是本接口的错误码列表，其他错误码可参考 [通用错误码](../../../dev_before/commErrCode)；调用接口遇到报错，可使用官方提供的 [API 诊断工具](https://developers.weixin.qq.com/console/devtools/debug?utm_source=api_errcode) 辅助定位和分析问题。

| 错误码   | 错误描述                             |
| -------- | ------------------------------------ |
| 10025102 | 快递公司不支持                       |
| 10025120 | 电子面单帐号列表为空，请检查请求参数 |

## [#](#_7-适用范围) 7. 适用范围

本接口在不同账号类型下的可调用情况：

| 微信小店 | 小店供货商 |
| -------- | ---------- |
| ✔        | ✔          |

- ✔：该账号可调用此接口
- 其他未明确声明的账号类型，如无特殊说明，均不可调用此接口；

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
