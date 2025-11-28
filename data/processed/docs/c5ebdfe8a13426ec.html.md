# 保障单更新通知

> https://developers.weixin.qq.com/doc/store/shop/notify/aftersale_callback/channels_ec_guarantee_update.html

**文档路径**: 事件通知 > 售后管理 > 保障单更新通知

---

事件通知 / 售后管理 / 保障单更新通知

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

事件通知 /售后管理 /保障单更新通知 /

# [#](#保障单更新通知) 保障单更新通知

### [#](#接口说明) 接口说明

视频号小店会通过该接口将保障单更新的消息通知给商户。

相关 API 接口：

- [商家获取保障单列表](../../API/channels-shop-aftersale/api_searchguaranteeorder)
- [获取保障单详情](../../API/channels-shop-aftersale/api_getguaranteeorder)
- [商家同意保障单申请](../../API/channels-shop-aftersale/api_merchantacceptguarantee)
- [商家协商保障单](../../API/channels-shop-aftersale/api_merchantmodifyguarantee)
- [商家举证保障单](../../API/channels-shop-aftersale/api_merchantproofguarantee)
- [商家拒绝保障单申请](../../API/channels-shop-aftersale/api_merchantrefuseguarantee)

### [#](#注意事项) 注意事项

- 回调url设置和消息推送规则需参考[消息推送文档](../../dev_before/message_push) ，如果设置的回调url无法访问，商户将无法收视频号小店发送的通知；

### [#](#请求参数说明) 请求参数说明

| 参数                                | 类型                   | 描述                                                                                                               |
| ----------------------------------- | ---------------------- | ------------------------------------------------------------------------------------------------------------------ |
| ToUserName                          | string                 | 小店UserName                                                                                                       |
| FromUserName                        | string                 | 固定的OpenID                                                                                                       |
| CreateTime                          | number                 | 事件时间，Unix时间戳，即格林威治时间1970年01月01日00时00分00秒(北京时间1970年01月01日08时00分00秒)起至现在的总秒数 |
| MsgType                             | string                 | 消息类型，固定为 event                                                                                             |
| Event                               | string                 | 事件类型，本接口固定为 channels_ec_guarantee_update                                                                |
| finder_shop_guarantee_status_update | object EcGuaranteeInfo | 事件主体，结构体详情请参考EcGuaranteeInfo                                                                          |

### [#](#请求参数示例（解密后的明文JSON）) 请求参数示例（解密后的明文JSON）

```language-json
{
"ToUserName": "gh\_\*",
"FromUserName": "OpenID",
"CreateTime": 1662480000,
"MsgType": "event",
"Event": "channels\_ec\_guarantee\_update",
"finder\_shop\_guarantee\_status\_update": {
"status": "STATUS\_PAY\_SUCC",
"guarantee\_order\_id": "1234567",
"order\_id":"12345"
}
}
```

### [#](#返回参数说明) 返回参数说明

只需直接返回字符串

### [#](#返回参数示例) 返回参数示例

```language-text
success
```

### [#](#结构体) 结构体

#### [#](#EcGuaranteeInfo) EcGuaranteeInfo

事件主体

| 参数               | 类型   | 描述                            |
| ------------------ | ------ | ------------------------------- |
| status             | String | 保障单状态，参考GuaranteeStatus |
| guarantee_order_id | string | 小店保障单号                    |
| order_id           | string | 小店订单号                      |

### [#](#枚举值) 枚举值

#### [#](#GuaranteeStatus) GuaranteeStatus

#### [#](#保障单状态) 保障单状态

| 枚举值                      | 描述                     |
| --------------------------- | ------------------------ |
| STATUS_WAIT_MERCHANT_HANDLE | 等待商家处理             |
| STATUS_WAIT_PLATFORM_HANDLE | 等待平台处理             |
| STATUS_WAIT_USER_CONFIRM    | 等待用户确认             |
| STATUS_WAIT_MERCHANT_PROOF  | 等待商家举证             |
| STATUS_WAIT_USER_PROOF      | 等待用户举证             |
| STATUS_WAIT_BOTH_PROOF      | 等待双方举证             |
| STATUS_WAIT_OP_COMFIRM      | 等待OP确认               |
| STATUS_WAIT_PAYSCORE_DONE   | 等待支付分付款           |
| STATUS_NO_NEED_PAY          | 无需赔付                 |
| STATUS_PAYING               | 赔付中                   |
| STATUS_PAY_BLOCK            | 假一赔四金额异常，待确认 |
| STATUS_PAY_SUCC             | 赔付成功                 |
| STATUS_PAY_FAIL             | 赔付失败                 |
| STATUS_USER_CANCEL          | 用户取消申请             |

The translations are provided by WeChat Translation and are for reference only. In case of any inconsistency and discrepancy between the Chinese version and the English version, the Chinese version shall prevail.Incorrect translation. [Tap to report.](javascript:;)

- 复制
- 问题反馈

[反馈](javascript:;)
