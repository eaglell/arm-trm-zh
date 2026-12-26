##### ​D18.1.2
Records

##### D18.1.2 Records

A record consists of multiple packets. A record comprises, in ascending address order:

- A sequence of headers, each followed by their payload byte or bytes.

- Either:

  - An End packet header.

  - A Timestamp packet.

Figures in this chapter show each packet as a sequence of bytes. <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D18-Statistical-Profiling-Extension-Sample-Record-Specification/-D18-1-About-the-Statistical-Profiling-Extension-sample-records/-D18-1-2-Records?lang=en#fig_spe_example_packet" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D18-Statistical-Profiling-Extension-Sample-Record-Specification/-D18-1-About-the-Statistical-Profiling-Extension-sample-records/-D18-1-2-Records?lang=en#fig_spe_example_packet">Figure D18-1</a> shows how bytes are stored in memory in increasing addresses from left to right.

<div id="fig_spe_example_packet" class="documents-fignone">

<div>

<span class="documents-figcap">Figure D18-1 Convention for packet description</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a88c?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a88c" alt="Convention for packet description" />

</div>

In some sections, the figures are split into separate figures for the header byte and payload bytes. For instance, where the number of payload bytes varies according to a field in the header.

The header bytes and payload bytes are described in ascending memory address order. Within a payload value, values are in little-endian byte order.

The size of the access granule for writes to the Profiling Buffer by the Statistical Profiling Unit is <span class="small">IMPLEMENTATION DEFINED</span>, up to a maximum of 2KB. The size of the access granule can vary from time to time.
