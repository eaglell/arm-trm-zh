##### ​B2.5.5 自 Armv9.5 起对推测效应的限制

##### B2.5.5 自 Armv9.5 起对推测效应的限制

如果实现了 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_bti" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_bti">FEAT_BTI</a>：

- 在推测下预测或执行、进入受保护页面（Guarded Page）且落到预期 BTI 指令以外指令上的分支，同样受到防护，以免这些指令被推测执行。
