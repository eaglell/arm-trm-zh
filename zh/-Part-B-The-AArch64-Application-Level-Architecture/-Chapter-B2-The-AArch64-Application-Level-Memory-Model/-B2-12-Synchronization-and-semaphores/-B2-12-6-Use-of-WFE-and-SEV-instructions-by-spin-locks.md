##### ​B2.12.6 自旋锁对 WFE 和 SEV 指令的使用

##### B2.12.6 自旋锁对 WFE 和 SEV 指令的使用

Armv8 提供了等待事件（Wait For Event）、发送事件（Send Event）和发送本地事件（Send Event Local）指令，即 `WFE`、`SEV` 和 `SEVL`，它们可帮助降低由 PE 反复尝试获取自旋锁（spin-lock）所导致的功耗和总线争用。这些指令可以在应用级使用，但完整理解它们的作用需要对异常的系统级理解。它们在 <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-7-Mechanisms-for-entering-a-low-power-state/-D1-7-1-Wait-for-Event?lang=en#beijhbbd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-7-Mechanisms-for-entering-a-low-power-state/-D1-7-1-Wait-for-Event?lang=en#beijhbbd">等待事件</a>中描述。不过，在 Armv8 中，当某个 PE 的全局监视器从独占访问状态变为开放访问状态时，会产生一个事件。

> #### Note
>
> 这等同于在监视器状态已改变的那个 PE 上执行一条 `SEVL` 指令。它免除了自旋锁代码在清除自旋锁之后包含 `SEV` 指令的需要。
