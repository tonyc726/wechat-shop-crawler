# 获取店铺开播列表

> https://developers.weixin.qq.com/doc/store/shop/API/compass/api_getshoplivelist.html

**文档路径**: API 接口 > 罗盘商家版 > 获取店铺开播列表

---

API 接口 / 罗盘商家版 / 获取店铺开播列表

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

API 接口 /罗盘商家版 /获取店铺开播列表 /

# [#](#获取店铺开播列表) 获取店铺开播列表

[调试诊断](https://developers.weixin.qq.com/console/devtools/debug?utm_source=api_tools)

> 接口应在服务器端调用，不可在前端（小程序、网页、APP等）直接调用，具体可参考[接口调用指南](https://developers.weixin.qq.com/doc/oplatform/developers/dev/guide.html)

接口英文名：getshoplivelist

通过该接口可获取店铺开播列表。

## [#](#_1-调用方式) 1. 调用方式

### [#](#HTTPS-调用) HTTPS 调用

```language-bash
POST https://api.weixin.qq.com/channels/ec/compass/shop/live/list/get?access\_token=ACCESS\_TOKEN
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

| 参数名    | 类型   | 必填 | 示例            | 说明               |
| --------- | ------ | ---- | --------------- | ------------------ |
| ds        | string | 是   | 20240520        | 日期，格式YYYYMMDD |
| finder_id | string | 是   | sphCYiuJfqc5xm6 | 视频号ID           |

## [#](#_3-返回参数) 3. 返回参数

### [#](#返回体-Response-Payload) 返回体 `Response Payload`

| 参数名    | 类型     | 示例 | 说明     |
| --------- | -------- | ---- | -------- |
| errcode   | number   | 0    | 错误码   |
| errmsg    | string   | ok   | 错误信息 |
| live_list | objarray |      | 开播列表 |

### [#](#Res-live-list-Array-Object-Payload) Res.live_list(Array) `Object Payload`

开播列表

| 参数名             | 类型   | 说明                 |
| ------------------ | ------ | -------------------- |
| live_id            | string | 直播id               |
| live_title         | string | 直播标题             |
| live_time          | string | 开播时间，unix时间戳 |
| live_duration      | string | 直播时长             |
| live_cover_img_url | string | 直播封面             |

## [#](#_4-注意事项) 4. 注意事项

本接口无特殊注意事项

## [#](#_5-代码示例) 5. 代码示例

请求示例

```language-json
{
"ds": "20240520",
"finder\_id": "sphCYiuJfqc5xm6"
}
```

返回示例

```language-json
{
"errcode": 0,
"errmsg": "ok",
"live\_list": [
{
"live\_id": "export/UzFfAgtgekIEAQAAAAAA7H0w5NglsgAAAAstQy6ubaLX4KHWvLEZgBPEkKEQAGAUFbyEzNPgMJr0ltCVZdoYnc3iKOwF3f-P",
"live\_title": "",
"live\_time": "1715411591",
"live\_duration": "665",
"live\_cover\_img\_url": "http://wxapp.tc.qq.com/251/20350/stodownload?m=34af50dc00cbf7b0f8f0cab3ba43ea54&filekey=30350201010421301f020200fb0402535a041034af50dc00cbf7b0f8f0cab3ba43ea5402030136f0040d00000004627466730000000132&hy=SZ&storeid=5657c127d000e07771a454a71000000fb00004f7e535a19f69bc1e6a3d6725&dotrans=0&bizid=1023"
},
{
"live\_id": "export/UzFfAgtgekIEAQAAAAAAAkYHTK6vkAAAAAstQy6ubaLX4KHWvLEZgBPEsaEsWzNJC7yEzNPgMJqXNdVJbsXgEd2QUtC5OIeu",
"live\_title": "",
"live\_time": "1715412297",
"live\_duration": "1625",
"live\_cover\_img\_url": "http://wxapp.tc.qq.com/251/20350/stodownload?m=34af50dc00cbf7b0f8f0cab3ba43ea54&filekey=30350201010421301f020200fb0402535a041034af50dc00cbf7b0f8f0cab3ba43ea5402030136f0040d00000004627466730000000132&hy=SZ&storeid=5657c127d000e07771a454a71000000fb00004f7e535a19f69bc1e6a3d6725&dotrans=0&bizid=1023"
},
{
"live\_id": "export/UzFfAgtgekIEAQAAAAAAk8Mwt7aD8AAAAAstQy6ubaLX4KHWvLEZgBPEu6F0VChZDryEzNPgMJqEDY5WqvniwQgbJOTVvWFg",
"live\_title": "",
"live\_time": "1715413937",
"live\_duration": "434",
"live\_cover\_img\_url": "http://wxapp.tc.qq.com/251/20350/stodownload?m=34af50dc00cbf7b0f8f0cab3ba43ea54&filekey=30350201010421301f020200fb0402535a041034af50dc00cbf7b0f8f0cab3ba43ea5402030136f0040d00000004627466730000000132&hy=SZ&storeid=5657c127d000e07771a454a71000000fb00004f7e535a19f69bc1e6a3d6725&dotrans=0&bizid=1023"
},
{
"live\_id": "export/UzFfAgtgekIEAQAAAAAArlcp9BbHOAAAAAstQy6ubaLX4KHWvLEZgBPEiqEUeB1PD7yEzNPgMJqdjdg2bPmVps73BdBCsEqr",
"live\_title": "",
"live\_time": "1715414385",
"live\_duration": "998",
"live\_cover\_img\_url": "http://wxapp.tc.qq.com/251/20350/stodownload?m=34af50dc00cbf7b0f8f0cab3ba43ea54&filekey=30350201010421301f020200fb0402535a041034af50dc00cbf7b0f8f0cab3ba43ea5402030136f0040d00000004627466730000000132&hy=SZ&storeid=5657c127d000e07771a454a71000000fb00004f7e535a19f69bc1e6a3d6725&dotrans=0&bizid=1023"
}
]
}
```

## [#](#_6-错误码) 6. 错误码

以下是本接口的错误码列表，其他错误码可参考 [通用错误码](../../dev_before/commErrCode)；调用接口遇到报错，可使用官方提供的 [API 诊断工具](https://developers.weixin.qq.com/console/devtools/debug?utm_source=api_errcode) 辅助定位和分析问题。

| 错误码   | 错误描述      |
| -------- | ------------- |
| 10023001 | finder_id有误 |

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
  - live_list(Array)

- 4. 注意事项

- 5. 代码示例

- 6. 错误码

- 7. 适用范围

- 复制
- 问题反馈

[反馈](javascript:;)
