##### ​D5.3.15 Cycle Count Format 1_1 with count
Packet

##### D5.3.15 Cycle Count Format 1_1 with count Packet

Purpose  
Indicates a *Cycle Count element*.

Configurations  
All the following conditions must be met:

- TRCIDR0.COMMOPT == `0b1`.

- TRCIDR0.TRCCCI == `0b1`.

###### Packet Layout

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure D5-18 Cycle Count Format 1_1 with count Packet</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a4ac?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a4ac" alt="Cycle Count Format 1_1 with count Packet" />

</div>

###### Field descriptions

C0  
Continuation Bit.

The encoding for this field is Unary code.

<div>

| C0    | Description                                     |
|-------|-------------------------------------------------|
| `0b0` | Last byte in this section.                      |
| `0b1` | At least one more byte follows in this section. |

</div>

COUNT  
Indicates the number of PE clock cycles that have occurred between the 2 most recent *Commit elements* that both had a *Cycle Count element* associated with them. The cycle count is COUNT+cc_threshold.

The encoding for this field is unsigned LE128n.

###### Element sequence

This packet encodes the following sequence:

1.  *Cycle Count element*.

###### Additional information

For more information about the decoding of this packet see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-6-Use-of-the-Embedded-Trace-and-Trace-Buffer-Extensions/-K10-6-2-Stage-1--parsing-the-byte-stream?lang=en#ete_pseudocode_cyclecountformat1packet" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-6-Use-of-the-Embedded-Trace-and-Trace-Buffer-Extensions/-K10-6-2-Stage-1--parsing-the-byte-stream?lang=en#ete_pseudocode_cyclecountformat1packet">CycleCountFormat1Packet()</a>.
