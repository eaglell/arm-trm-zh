##### ​D18.1.3
Protocol framing packets and forwards compatibility

##### D18.1.3 Protocol framing packets and forwards compatibility

The padding header, Timestamp packet, and end packet are protocol framing packets that frame the records created by the Statistical Profiling Unit. Only padding headers are permitted between records.

The packet types are described in the following sections. Software must ignore unknown packets, using the size field encoded in the header. This includes packets containing reserved values in fields.

The following sections give an overview of the Statistical Profiling Unit packets output to a memory-mapped Profiling Buffer or Device memory:

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D18-Statistical-Profiling-Extension-Sample-Record-Specification/-D18-1-About-the-Statistical-Profiling-Extension-sample-records/-D18-1-4-Statistical-Profiling-Extension-protocol-packet-headers?lang=en#packet_spe_index" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D18-Statistical-Profiling-Extension-Sample-Record-Specification/-D18-1-About-the-Statistical-Profiling-Extension-sample-records/-D18-1-4-Statistical-Profiling-Extension-protocol-packet-headers?lang=en#packet_spe_index">Statistical Profiling Extension protocol packet headers</a>
