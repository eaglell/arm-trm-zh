#### ​H5.1 About the Embedded Cross-Trigger

#### H5.1 About the Embedded Cross-Trigger

The *Embedded Cross-Trigger* (ECT) allows a debugger to:

- Send trigger events to a PE. For example, this might be done to halt the PE.

- Send a trigger event to one or more PEs, or other system components, when a trigger event occurs on another PE or system component. For example, this might be done to halt all PEs when one individual PE halts.

<a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H5-The-Embedded-Cross-Trigger-Interface/-H5-1-About-the-Embedded-Cross-Trigger?lang=en#fig_chdfcjce" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H5-The-Embedded-Cross-Trigger-Interface/-H5-1-About-the-Embedded-Cross-Trigger?lang=en#fig_chdfcjce">Figure H5-1</a> shows the logical structure of an ECT.

<div id="fig_chdfcjce" class="documents-fignone">

<div>

<span class="documents-figcap">Figure H5-1 Structure of an Embedded Cross-Trigger</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e30a104f53664ed8b30d?token=" class="document-resource" data-document-resource-id="6b23e30a104f53664ed8b30d" alt="Structure of an Embedded Cross-Trigger" />

</div>

The ECT can deliver many types of trigger events, which are described in the following sections:

- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H5-The-Embedded-Cross-Trigger-Interface/-H5-4-Description-and-allocation-of-CTI-triggers/-H5-4-1-Debug-request-trigger-event?lang=en#chdiacjj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H5-The-Embedded-Cross-Trigger-Interface/-H5-4-Description-and-allocation-of-CTI-triggers/-H5-4-1-Debug-request-trigger-event?lang=en#chdiacjj">Debug request trigger event</a>.

- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H5-The-Embedded-Cross-Trigger-Interface/-H5-4-Description-and-allocation-of-CTI-triggers/-H5-4-2-Restart-request-trigger-event?lang=en#chdjabah" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H5-The-Embedded-Cross-Trigger-Interface/-H5-4-Description-and-allocation-of-CTI-triggers/-H5-4-2-Restart-request-trigger-event?lang=en#chdjabah">Restart request trigger event</a>.

- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H5-The-Embedded-Cross-Trigger-Interface/-H5-4-Description-and-allocation-of-CTI-triggers/-H5-4-3-Cross-halt-trigger-event?lang=en#chdfaide" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H5-The-Embedded-Cross-Trigger-Interface/-H5-4-Description-and-allocation-of-CTI-triggers/-H5-4-3-Cross-halt-trigger-event?lang=en#chdfaide">Cross-halt trigger event</a>.

- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H5-The-Embedded-Cross-Trigger-Interface/-H5-4-Description-and-allocation-of-CTI-triggers/-H5-4-4-Performance-Monitors-overflow-trigger-event?lang=en#chdijjgh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H5-The-Embedded-Cross-Trigger-Interface/-H5-4-Description-and-allocation-of-CTI-triggers/-H5-4-4-Performance-Monitors-overflow-trigger-event?lang=en#chdijjgh">Performance Monitors overflow trigger event</a>.

- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H5-The-Embedded-Cross-Trigger-Interface/-H5-4-Description-and-allocation-of-CTI-triggers/-H5-4-6-Generic-trace-external-input-trigger-events?lang=en#chdfecgc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H5-The-Embedded-Cross-Trigger-Interface/-H5-4-Description-and-allocation-of-CTI-triggers/-H5-4-6-Generic-trace-external-input-trigger-events?lang=en#chdfecgc">Generic trace external input trigger events</a>.

- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H5-The-Embedded-Cross-Trigger-Interface/-H5-4-Description-and-allocation-of-CTI-triggers/-H5-4-7-Generic-trace-external-output-trigger-events?lang=en#chdiafid" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H5-The-Embedded-Cross-Trigger-Interface/-H5-4-Description-and-allocation-of-CTI-triggers/-H5-4-7-Generic-trace-external-output-trigger-events?lang=en#chdiafid">Generic trace external output trigger events</a>.

- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H5-The-Embedded-Cross-Trigger-Interface/-H5-4-Description-and-allocation-of-CTI-triggers/-H5-4-8-Generic-CTI-interrupt-trigger-event?lang=en#chdcgjbc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H5-The-Embedded-Cross-Trigger-Interface/-H5-4-Description-and-allocation-of-CTI-triggers/-H5-4-8-Generic-CTI-interrupt-trigger-event?lang=en#chdcgjbc">Generic CTI interrupt trigger event</a>.

From the introduction of Armv8, an implementation must:

- Include a Cross-Trigger interface, CTI.

- Implement at least the input and output triggers defined in this architecture.

In addition, see <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H5-The-Embedded-Cross-Trigger-Interface/-H5-3-Cross-triggers-on-a-PE-in-an-Arm-A-profile-implementation?lang=en#chddcchf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H5-The-Embedded-Cross-Trigger-Interface/-H5-3-Cross-triggers-on-a-PE-in-an-Arm-A-profile-implementation?lang=en#chddcchf">Cross-triggers on a PE in an Arm A-profile implementation</a>.

Arm recommends that this Cross-Trigger interface includes:

- The ability to route trigger events between Trace Units, which typically have advanced event triggering logic.

- An output trigger to the interrupt controller.

Also, Arm recommends that the Embedded Cross-Trigger includes the capability to send and receive <span class="small">IMPLEMENTATION DEFINED</span> system trigger events to and from other system components, including a system counter, using a system CTI. See <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-2-Memory-mapped-counter-module/-I2-2-2-Halt-on-debug?lang=en#babeegie" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-2-Memory-mapped-counter-module/-I2-2-2-Halt-on-debug?lang=en#babeegie">Halt-on-debug</a>.

> #### Note
>
> The ECT and CTI must only signal trigger events for external debugging. They must not route software events, such as interrupts. For example, the Performance Monitors overflow input trigger is provided to allow entry to Debug state on a counter overflow, and the output trigger to the interrupt controller is provided to generally allow events from the external debug subsystem to be routed to a software agent. However, the combination of the two must not be used as a mechanism to route Performance Monitors overflows to an interrupt controller.

> #### Note
>
> CTI version 1 (CTIv1) is defined by the *CoreSight™ SoC Technical Reference Manual*. CTIv2 extends CTIv1 with the addition of the input channel gate. See <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H5-The-Embedded-Cross-Trigger-Interface/-H5-1-About-the-Embedded-Cross-Trigger/-H5-1-2-Implementation-with-CTIv2?lang=en#cegdjhih" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H5-The-Embedded-Cross-Trigger-Interface/-H5-1-About-the-Embedded-Cross-Trigger/-H5-1-2-Implementation-with-CTIv2?lang=en#cegdjhih">Implementation with CTIv2</a>.
