# WeatherKit v3.3.2 日志隐私核查

2026-12-06 · iRingo Loon 插件 · 提交 `c40e8f8a13c8304a7ef500cb74acc5948af14b3f`

## 结论

官方 Loon 插件声明默认日志等级为 WARN，五条脚本规则都显式传入 LogLevel。发布包初始化时，日志组件在处理天气请求前先解析脚本参数并应用这个等级。四个冷启动离线检查显示，在显式传入 WARN 或 OFF 时，请求和响应样例均正常结束，捕获的脚本日志均无原始 URL 或样例位置。发布包仍然会打印版本等启动信息。

INFO 及以上仍值得修复。两个发布包都含有记录完整配置的 INFO 调用，配置可包含三个天气供应商的令牌。响应入口还会记录完整 URL 和路径，命中天气接口时路径包含查询坐标。DEBUG 和 ALL 在依赖层还有两处额外输出：启动时记录完整脚本参数，合并设置时记录配置并逐项记录值。因此仅在 WeatherKit 应用层删除一条 Settings 日志，不能覆盖详细日志档位。这些结论来自静态检查；测试仅使用合成配置，没有读取手机日志或使用真实令牌。

## 基线与证据

| 官方资产 | SHA-256 |
|---|---|
| iRingo.WeatherKit.lpx | e994f11d8eb987b81bda0c682e95287d4ee166cabf8a5563d2fa8aa4bdfe3e24 |
| request.bundle.js | da05af299dd2172e1c25a2bff349cdda268114ee7fc43340cc48da29c76ea033 |
| response.bundle.js | ce1db90d77c44fce972db0c2e319845fc1d6a276d41d772c0294882e59d7f999 |

v3.3.2 锁定 `@nsnanocat/util@2.7.4`。测试前已将原始 npm 压缩包与 release 锁文件中的 SHA-512 比对。依据包括 [插件清单](https://github.com/NSRingo/WeatherKit/releases/download/v3.3.2/iRingo.WeatherKit.lpx)、[发布文件](https://github.com/NSRingo/WeatherKit/releases/tag/v3.3.2)、[依赖锁](https://github.com/NSRingo/WeatherKit/blob/v3.3.2/package-lock.json)、[脚本参数初始化](https://unpkg.com/@nsnanocat/util@2.7.4/lib/argument.mjs)、[配置合并](https://unpkg.com/@nsnanocat/util@2.7.4/getStorage.mjs)。

## 修复与验证

| 文件 | 作用 |
|---|---|
| weatherkit-v3.3.2.patch | 删除请求、响应和部分供应商代码中记录完整 URL、坐标、设置或令牌的日志。包含六档日志回归测试。 |
| util-2.7.4.patch | 保留参数解析、配置优先级、数值转换和阶段日志，删除脚本参数、存储对象、合并配置和逐项值的日志。 |
| release-controls.mjs | 对 SHA-256 匹配的原版发布包做 WARN、OFF 对照。每个用例独立创建模拟 Loon 的运行环境，使用空持久化存储，无联网接口。 |
| release-tests.txt、privacy-tests.txt、upstream-tests.txt | 实际测试输出，分别为 4、6、13 项通过。 |

修复后的六项测试各用独立进程，从模块加载前捕获日志，同时验证合成令牌仍能正常读取、天气与预警路径仍能解析到正确坐标。另运行了上游的 Worker 路由适配器与重写模块共 13 项测试。以上均为局部测试。GitHub Packages 对锁定的 `@nsringo/weatherkit@1.1.2` 返回 401，本轮未完成完整构建、修复后发布包的端到端测试或 Loon 真机验证。供应商异常堆栈、其他响应数据和代理软件自身的请求历史仍在本轮范围之外。

## 维护者复核

公开版项目补丁删去了两处包含上游默认令牌的上下文。在指定提交的干净检出中用 `git apply --unidiff-zero` 应用此补丁。已核对应用后的九个文件与受测版本逐字节相同。在 `@nsnanocat/util@2.7.4` 源码根目录应用依赖补丁。临时本地验证也可以在已安装的该版本依赖目录内应用依赖补丁；重新安装依赖会覆盖这一步。长期交付需要发布并锁定修复后的依赖，再构建和测试两个 WeatherKit bundle。

两份补丁应用后，在 WeatherKit 根目录运行：

```sh
node --test tests/logPrivacy.test.mjs
node --test tests/honoWorkerAdapter.test.mjs tests/severeWeatherRewriteModules.test.mjs
```

把 v3.3.2 官方两个 bundle 按原文件名放入同一目录，即可独立复核原版的低日志等级对照：

```sh
WEATHERKIT_BUNDLE_DIR=/path/to/v3.3.2-assets node --test release-controls.mjs
```

研究状态为本地候选修复，未经上游合并或发布。
