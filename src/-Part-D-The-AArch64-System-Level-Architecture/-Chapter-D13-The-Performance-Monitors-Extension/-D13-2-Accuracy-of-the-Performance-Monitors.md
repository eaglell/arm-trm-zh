#### ​D13.2 Accuracy of the Performance
Monitors

#### D13.2 Accuracy of the Performance Monitors

The Performance Monitors:

- Are a non-invasive debug component. See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-2-Accuracy-of-the-Performance-Monitors/-D13-2-1-Non-invasive-behavior?lang=en#cacdgiag" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-2-Accuracy-of-the-Performance-Monitors/-D13-2-1-Non-invasive-behavior?lang=en#cacdgiag">Non-invasive behavior</a>.

- Must provide broadly accurate and statistically useful count information.

However, the Performance Monitors allow for:

- A reasonable degree of inaccuracy in the counts to keep the implementation and validation cost low. See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-2-Accuracy-of-the-Performance-Monitors/-D13-2-2-A-reasonable-degree-of-inaccuracy?lang=en#cacjabcb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-2-Accuracy-of-the-Performance-Monitors/-D13-2-2-A-reasonable-degree-of-inaccuracy?lang=en#cacjabcb">A reasonable degree of inaccuracy</a>.

- <span class="small">IMPLEMENTATION DEFINED</span> controls, such as those in ACTLR registers, that software must configure before using certain PMU events. For example, to configure how the PE generates PMU events for components such as external caches and external memory.

- Other <span class="small">IMPLEMENTATION DEFINED</span> controls, such as those in ACTLR registers, to optionally put the PE in an operating state that might do one or both of the following:

  - Change the level of non-invasiveness of the Performance Monitors so that enabling an event counter can impact the performance or behavior of the PE.

  - Allow inaccurate counts. This includes, but is not limited to, cycle counts.
