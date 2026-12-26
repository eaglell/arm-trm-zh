##### ​D5.3.25
Event Packet

##### D5.3.25 Event Packet

Purpose  
Indicates 1-4 *Event elements*.

Configurations  
All.

###### Packet Layout

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure D5-28 Event Packet</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ac84?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ac84" alt="Event Packet" />

</div>

###### Field descriptions

V0  
Event 0 indicator.

The encoding for this field is POD.

<div>

| V0    | Description                 |
|-------|-----------------------------|
| `0b0` | *ETEEvent* 0 did not occur. |
| `0b1` | *ETEEvent* 0 occurred.      |

</div>

V1  
Event 1 indicator.

The encoding for this field is POD.

<div>

| V1    | Description                 |
|-------|-----------------------------|
| `0b0` | *ETEEvent* 1 did not occur. |
| `0b1` | *ETEEvent* 1 occurred.      |

</div>

V2  
Event 2 indicator.

The encoding for this field is POD.

<div>

| V2    | Description                 |
|-------|-----------------------------|
| `0b0` | *ETEEvent* 2 did not occur. |
| `0b1` | *ETEEvent* 2 occurred.      |

</div>

V3  
Event 3 indicator.

The encoding for this field is POD.

<div>

| V3    | Description                 |
|-------|-----------------------------|
| `0b0` | *ETEEvent* 3 did not occur. |
| `0b1` | *ETEEvent* 3 occurred.      |

</div>

###### Additional information

For more information about the decoding of this packet see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-6-Use-of-the-Embedded-Trace-and-Trace-Buffer-Extensions/-K10-6-2-Stage-1--parsing-the-byte-stream?lang=en#ete_pseudocode_eventtracingpacket" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-6-Use-of-the-Embedded-Trace-and-Trace-Buffer-Extensions/-K10-6-2-Stage-1--parsing-the-byte-stream?lang=en#ete_pseudocode_eventtracingpacket">EventTracingPacket()</a>.

> #### Note
>
> \[V3, V2, V1, V0\] != `0b0000` as this is decoded as an Ignore Packet.
