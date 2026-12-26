##### ​D16.2.4 Accuracy and non-invasive
behavior

##### D16.2.4 Accuracy and non-invasive behavior

The activity monitors are a non-invasive component which must provide broadly accurate and statistically useful count information.

The implementation of an architecturally required event might create a conflict between the requirement to be non-invasive and the requirement to present an accurate value of the count under normal operating conditions. An implementation might provide an <span class="small">IMPLEMENTATION DEFINED</span> control that disables accurate count of the event to restore performance and document the impact on performance of accurate counting. The expectations for non-invasive behavior and the degree of inaccuracy of the activity monitors are otherwise as described for the Performance Monitors architecture.

> #### Note
>
> For information on the expectations for non-invasive behavior and the degree of inaccuracy of the Performance Monitors, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-2-Accuracy-of-the-Performance-Monitors/-D13-2-1-Non-invasive-behavior?lang=en#cacdgiag" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-2-Accuracy-of-the-Performance-Monitors/-D13-2-1-Non-invasive-behavior?lang=en#cacdgiag">Non-invasive behavior</a> and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-2-Accuracy-of-the-Performance-Monitors/-D13-2-2-A-reasonable-degree-of-inaccuracy?lang=en#cacjabcb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-2-Accuracy-of-the-Performance-Monitors/-D13-2-2-A-reasonable-degree-of-inaccuracy?lang=en#cacjabcb">A reasonable degree of inaccuracy</a>.
