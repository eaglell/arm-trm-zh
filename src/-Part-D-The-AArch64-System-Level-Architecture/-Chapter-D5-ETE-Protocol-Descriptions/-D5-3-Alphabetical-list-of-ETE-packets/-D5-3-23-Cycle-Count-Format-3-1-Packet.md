##### ​D5.3.23 Cycle Count Format 3_1
Packet

##### D5.3.23 Cycle Count Format 3_1 Packet

Purpose  
Indicates a *Cycle Count element*.

Configurations  
All the following conditions must be met:

- TRCIDR0.COMMOPT == `0b1`.

- TRCIDR0.TRCCCI == `0b1`.

###### Packet Layout

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure D5-26 Cycle Count Format 3_1 Packet</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a903?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a903" alt="Cycle Count Format 3_1 Packet" />

</div>

###### Field descriptions

BB  
Indicates the cycle value. The cycle count is calculated from cc_threshold + BB.

The encoding for this field is POD.

###### Element sequence

This packet encodes the following sequence:

1.  *Cycle Count element*.

###### Additional information

For more information about the decoding of this packet see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-6-Use-of-the-Embedded-Trace-and-Trace-Buffer-Extensions/-K10-6-2-Stage-1--parsing-the-byte-stream?lang=en#ete_pseudocode_cyclecountformat3packet" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-6-Use-of-the-Embedded-Trace-and-Trace-Buffer-Extensions/-K10-6-2-Stage-1--parsing-the-byte-stream?lang=en#ete_pseudocode_cyclecountformat3packet">CycleCountFormat3Packet()</a>.
