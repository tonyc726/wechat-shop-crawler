# 获取打印组件版本号

> https://developers.weixin.qq.com/doc/store/shop/product/merchant/ewaybill/ewaybill_printer/get_printer_version.html

**文档路径**: 开发指南 > 物流发货 > 电子面单 > 面单打印管理 > 获取打印组件版本号

---

开发指南 / 物流发货 / 电子面单 / 面单打印管理 / 获取打印组件版本号



* [微信小店](/doc/store/shop/)
* [联盟带货机构](/doc/store/leagueheadsupplier/)
* [带货助手](/doc/store/talent/)
* [供货商](/doc/store/supplier/)

[中文](javascript:;)

* ![](https://res.wx.qq.com/t/components/icons/base/translate_regular.svg)

中文

EN

取消

- [微信小店](javascript:;)

开发指南 /物流发货 /电子面单 /面单打印管理 /获取打印组件版本号 /

# [#](#获取打印组件版本号) 获取打印组件版本号

相关文档：[微信小店「打印组件」使用指南](https://store.weixin.qq.com/chengzhang/webdoc/wiki/544/6c826cffaccc0396/growth_center_manual_for_store)

发送指令给打印组件，获取打印组件的版本号

### [#](#请求示例) 请求示例

```language-js
const ws = new WebSocket('ws://127.0.0.1:12705');
ws.onopen = () => {
console.log('与打印组件建立连接成功: ');
ws.send(JSON.stringify({
requestID: '1234',
command: 'getAppInfo'
}))
};
ws.onmessage = (e) => {
const resp = JSON.parse(e.data || '{}')
if (resp.command === 'getAppInfo') {
console.log('打印组件版本信息: ', resp);
}
};
```

### [#](#返回参数示例) 返回参数示例

```language-json
{
"command": "getAppInfo",
"requestID": "1234",
"appInfo": {
"version": "1.3.4",
},
}
```

The translations are provided by WeChat Translation and are for reference only. In case of any inconsistency and discrepancy between the Chinese version and the English version, the Chinese version shall prevail.Incorrect translation. [Tap to report.](javascript:;)

* 复制
* 问题反馈

[反馈](javascript:;)