# 设置指定地址下区域仓库的优先级

> https://developers.weixin.qq.com/doc/store/shop/API/warehouse/api_setaddressprioritysort.html

**文档路径**: API 接口 > 区域仓库 > 设置指定地址下区域仓库的优先级

---

API 接口 / 区域仓库 / 设置指定地址下区域仓库的优先级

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

API 接口 /区域仓库 /设置指定地址下区域仓库的优先级 /

# [#](#设置指定地址下区域仓库的优先级) 设置指定地址下区域仓库的优先级

[调试诊断](https://developers.weixin.qq.com/console/devtools/debug?utm_source=api_tools)

> 接口应在服务器端调用，不可在前端（小程序、网页、APP等）直接调用，具体可参考[接口调用指南](https://developers.weixin.qq.com/doc/oplatform/developers/dev/guide.html)

接口英文名：setaddressprioritysort

可通过该接口对指定地址下区域仓库的优先级进行设置。

## [#](#_1-调用方式) 1. 调用方式

### [#](#HTTPS-调用) HTTPS 调用

```language-bash
POST https://api.weixin.qq.com/channels/ec/warehouse/address/prioritysort/set?access\_token=ACCESS\_TOKEN
```

### [#](#云调用) 云调用

- 调用方法：channels.ec.warehouse.address.prioritysort.set
- 出入参和 HTTPS 调用相同，调用方式可查看 [云调用](https://developers.weixin.qq.com/doc/oplatform/developers/dev/cloudCall.html) 说明文档

### [#](#第三方调用) 第三方调用

- 本接口支持第三方平台代微信小店商家调用。[第三方服务商调用模式介绍](../../dev_before/third_party_platforms)
- 该接口所属的权限集 id 为：129
- 服务商获得其中之一权限集授权后，可通过使用 [authorizer_access_token](https://developers.weixin.qq.com/doc/oplatform/developers/dev/AuthorizerAccessToken.html) 代微信小店商家进行调用，具体可查看 [第三方调用](https://developers.weixin.qq.com/doc/oplatform/Third-party_Platforms/2.0/api/Before_Develop/call_interface.html) 说明文档。

## [#](#_2-请求参数) 2. 请求参数

### [#](#查询参数-Query-String-parameters) 查询参数 `Query String parameters`

| 参数名       | 类型   | 必填 | 示例         | 说明                                                                                      |
| ------------ | ------ | ---- | ------------ | ----------------------------------------------------------------------------------------- |
| access_token | string | 是   | ACCESS_TOKEN | 接口调用凭证，可使用access_token（微信小店商家）、authorizer_access_token（服务商代调用） |

### [#](#请求体-Request-Payload) 请求体 `Request Payload`

| 参数名        | 类型   | 必填 | 说明                                   |
| ------------- | ------ | ---- | -------------------------------------- |
| address_id1   | number | 是   | 省份地址编码，可从获取区域仓库接口获得 |
| address_id2   | number | 否   | 市地址编码，可从获取区域仓库接口获得   |
| address_id3   | number | 否   | 区地址编码，可从获取区域仓库接口获得   |
| address_id4   | number | 否   | 街道地址编码，可从获取区域仓库接口获得 |
| priority_sort | array  | 否   | 按照out_warehouse_id排序优先级从高到低 |

## [#](#_3-返回参数) 3. 返回参数

### [#](#返回体-Response-Payload) 返回体 `Response Payload`

| 参数名  | 类型   | 说明     |
| ------- | ------ | -------- |
| errcode | number | 错误码   |
| errmsg  | string | 错误信息 |

## [#](#_4-注意事项) 4. 注意事项

参考[更新区域仓库存数量-注意事项-下单匹配原则](api_updatewarehousestock)，若没有通过该接口设置区域仓库的优先级，默认按照区域仓库创建时间作为优先级（越早创建优先级越高）。

## [#](#_5-代码示例) 5. 代码示例

请求示例

```language-json
{
"address\_id1": 440000000,
"address\_id2": 440100000,
"address\_id3": 440111000,
"address\_id4": 0,
"priority\_sort": ["test3", "test2"]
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

| 错误码   | 错误描述                       |
| -------- | ------------------------------ |
| 10020202 | out_warehouse_id不存在         |
| 10020203 | address_id非法，或关联关系非法 |
| 10020206 | 重复的out_warehouse_id         |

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

- 4. 注意事项

- 5. 代码示例

- 6. 错误码

- 7. 适用范围

- 复制
- 问题反馈

[反馈](javascript:;)
