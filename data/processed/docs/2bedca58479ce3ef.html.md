# 修改订单地址

> https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-order/api_changeorderaddress.html

**文档路径**: API 接口 > 订单管理 > 修改订单地址

---

API 接口 / 订单管理 / 修改订单地址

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

API 接口 /订单管理 /修改订单地址 /

# [#](#修改订单地址) 修改订单地址

[调试诊断](https://developers.weixin.qq.com/console/devtools/debug?utm_source=api_tools)

> 接口应在服务器端调用，不可在前端（小程序、网页、APP等）直接调用，具体可参考[接口调用指南](https://developers.weixin.qq.com/doc/oplatform/developers/dev/guide.html)

接口英文名：changeorderaddress

可通过该接口对订单地址进行修改。

相关事件通知： [订单其他信息更新](../../notify/order_callback/channels_ec_order_ext_info)

## [#](#_1-调用方式) 1. 调用方式

### [#](#HTTPS-调用) HTTPS 调用

```language-bash
POST https://api.weixin.qq.com/channels/ec/order/address/update?access\_token=ACCESS\_TOKEN
```

### [#](#云调用) 云调用

- 调用方法：channels.ec.order.address.update
- 出入参和 HTTPS 调用相同，调用方式可查看 [云调用](https://developers.weixin.qq.com/doc/oplatform/developers/dev/cloudCall.html) 说明文档

### [#](#第三方调用) 第三方调用

- 本接口支持第三方平台代微信小店商家调用。[第三方服务商调用模式介绍](../../dev_before/third_party_platforms)
- 该接口所属的权限集 id 为：131
- 服务商获得其中之一权限集授权后，可通过使用 [authorizer_access_token](https://developers.weixin.qq.com/doc/oplatform/developers/dev/AuthorizerAccessToken.html) 代微信小店商家进行调用，具体可查看 [第三方调用](https://developers.weixin.qq.com/doc/oplatform/Third-party_Platforms/2.0/api/Before_Develop/call_interface.html) 说明文档。

## [#](#_2-请求参数) 2. 请求参数

### [#](#查询参数-Query-String-parameters) 查询参数 `Query String parameters`

| 参数名       | 类型   | 必填 | 示例         | 说明                                                                                      |
| ------------ | ------ | ---- | ------------ | ----------------------------------------------------------------------------------------- |
| access_token | string | 是   | ACCESS_TOKEN | 接口调用凭证，可使用access_token（微信小店商家）、authorizer_access_token（服务商代调用） |

### [#](#请求体-Request-Payload) 请求体 `Request Payload`

| 参数名       | 类型   | 必填 | 说明                               |
| ------------ | ------ | ---- | ---------------------------------- |
| order_id     | number | 是   | 订单id，可通过获取订单列表接口获取 |
| user_address | object | 是   | 新地址                             |

### [#](#Body-user-address-Object-Payload) Body.user_address `Object Payload`

新地址

| 参数名                   | 类型   | 必填 | 说明                                                     |
| ------------------------ | ------ | ---- | -------------------------------------------------------- |
| user_name                | string | 否   | 收货人姓名，订单deliver_method=0必填                     |
| postal_code              | string | 否   | 邮编                                                     |
| province_name            | string | 否   | 省份，订单deliver_method=0必填                           |
| city_name                | string | 否   | 城市，订单deliver_method=0必填                           |
| county_name              | string | 否   | 区                                                       |
| detail_info              | string | 否   | 详细地址，订单deliver_method=0必填                       |
| national_code            | string | 否   | 国家码                                                   |
| tel_number               | string | 否   | 普通订单联系方式，订单deliver_method=0必填               |
| house_number             | string | 否   | 门牌号码                                                 |
| virtual_order_tel_number | string | 否   | 虚拟商品订单联系方式，虚拟商品订单必填(deliver_method=1) |

## [#](#_3-返回参数) 3. 返回参数

### [#](#返回体-Response-Payload) 返回体 `Response Payload`

| 参数名  | 类型   | 示例 | 说明     |
| ------- | ------ | ---- | -------- |
| errcode | number | 0    | 错误码   |
| errmsg  | string | ok   | 错误信息 |

## [#](#_4-注意事项) 4. 注意事项

未发货的订单可以修改，次数限制为5次。

## [#](#_5-代码示例) 5. 代码示例

请求示例

```language-json
{
"order\_id": "123456",
"user\_address": {
"user\_name": "陈先生",
"postal\_code": "2435245",
"province\_name": "广东",
"city\_name": "广州",
"county\_name": "海珠区",
"detail\_info": "大塘",
"national\_code": "234234",
"tel\_number": "24534252"
}
}
```

返回示例

```language-json
{
"errcode": 0,
"errmsg": "ok"
}
```

## [#](#_6-错误码) 6. 错误码

以下是本接口的错误码列表，其他错误码可参考 [通用错误码](../../dev_before/commErrCode)；调用接口遇到报错，可使用官方提供的 [API 诊断工具](https://developers.weixin.qq.com/console/devtools/debug?utm_source=api_errcode) 辅助定位和分析问题。

| 错误码  | 错误描述                                                             |
| ------- | -------------------------------------------------------------------- |
| 40097   | 请求体参数不正确，请检查各个参数是否按规范填写，具体原因请查看errmsg |
| 47001   | 请求体格式不正确，请检查请求体中各个参数的类型是否正确               |
| 100002  | 订单不存在，请检查订单id与token是否正确                              |
| 100003  | 订单更新过于频繁，更新订单失败，请重试                               |
| 606000  | 订单状态不正确，未发货订单才可以修改地址                             |
| 606001  | 修改地址次数已经达到上限，不可超过5次                                |
| 606002  | user_address字段未经过检查，请检查是否有必填字段未填写               |
| 6060451 | 手机号码不合法                                                       |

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
  - user_address

- 3. 返回参数
  - 返回体

- 4. 注意事项

- 5. 代码示例

- 6. 错误码

- 7. 适用范围

- 复制
- 问题反馈

[反馈](javascript:;)
