#### ​B1.1 关于应用级
程序员模型

#### B1.1 关于应用级程序员模型

本章包含应用程序开发所需的程序员模型信息。

本章中的信息不同于在操作系统或更高级系统软件之下服务和支持应用程序执行所需的系统信息。但是，要将应用级程序员模型置于适当的上下文中，需要一定的系统信息知识。

根据实现选择的不同，架构支持多个执行特权级别，由从 EL0 向上编号到 EL3 的不同*异常级别*（Exception level）指示。EL0 对应最低特权级别，通常被描述为非特权（unprivileged）。应用级程序员模型是在 EL0 执行的软件的程序员模型。更多信息请参见<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-1-Exception-levels?lang=en#beiegadj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-1-Exception-levels?lang=en#beiegadj">异常级别</a>。

系统软件决定软件运行所处的异常级别，从而决定其特权级别。当操作系统同时支持在 EL1 和 EL0 执行时，应用程序通常在 EL0 以非特权方式运行。这：

- 允许操作系统以独占或共享的方式将系统资源分配给应用程序。

- 提供一定程度的对其他进程的隔离保护，从而帮助保护操作系统免受故障软件的损害。

本章指出哪些地方需要一定的系统级理解，并在相关之处给出对系统级描述的引用。

在高于 EL0 的任何异常级别上的执行通常被称为特权执行。

有关架构系统级视图的更多信息，请参见<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model?lang=en#chdjhjjc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model?lang=en#chdjhjjc">AArch64 系统级程序员模型</a>。
