##### ​B2.9.4 Endianness of memory-mapped
peripherals

##### B2.9.4 Endianness of memory-mapped peripherals

All memory-mapped peripherals defined in the Arm architecture must be little-endian.

Peripherals to which this requirement applies include:

- Memory-mapped register interfaces to a debugger, or to a Cross Trigger Interface, see <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H8-About-the-External-Debug-Registers?lang=en#cihcaddh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H8-About-the-External-Debug-Registers?lang=en#cihcaddh">About the External Debug Registers</a>.

- The memory-mapped register interface to the system level implementation of the Generic Timer, see <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer?lang=en#cegiiegb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer?lang=en#cegiiegb">System Level Implementation of the Generic Timer</a>.

- A memory-mapped register interface to the Performance Monitors, see <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I3-Recommended-External-Interface-to-the-Performance-Monitors?lang=en#cegdjdjd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I3-Recommended-External-Interface-to-the-Performance-Monitors?lang=en#cegdjdjd">Recommended External Interface to the Performance Monitors</a>.

- A memory-mapped register interface to the Activity Monitors, see <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I4-Recommended-External-Interface-to-the-Activity-Monitors?lang=en#recextiact" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I4-Recommended-External-Interface-to-the-Activity-Monitors?lang=en#recextiact">Recommended External Interface to the Activity Monitors</a>.

- A memory-mapped register interface to the Memory System Resource Partitioning and Monitoring architecture (MPAM), see the *Arm® Memory System Resource Partitioning and Monitoring (MPAM) System Component Specification (ARM IHI 0099).*

- Memory-mapped register interfaces to an Arm Generic Interface Controller, see the *ARM<sup>®</sup> Generic Interrupt Controller Architecture Specification, GIC architecture version 3 and version 4.*

- The memory-mapped register interface to an Arm trace component. See, for example, the *Arm<sup>®</sup> Embedded Trace Macrocell Architecture Specification, ETMv4.*

<!-- -->

<!-- -->
