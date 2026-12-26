##### ​D5.3.17 Cancel Format 1 Packet

##### D5.3.17 Cancel Format 1 Packet

Purpose  
Indicates a *Cancel element* optionally followed by a *Mispredict element*.

Configurations  
TRCIDR8.MAXSPEC \> 0.

###### Packet Layout

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure D5-20 Cancel Format 1 Packet</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a736?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a736" alt="Cancel Format 1 Packet" />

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

CANCEL  
The number of *P0 elements* to be canceled.

The encoding for this field is unsigned LE128n.

<div>

| CANCEL | Description |
|--------|-------------|
| `0b0`  | Reserved.   |

</div>

M  
Mispredict element included in the packet.

The encoding for this field is POD.

<div>

| M     | Description                                                 |
|-------|-------------------------------------------------------------|
| `0b0` | No *Mispredict element* occurred.                           |
| `0b1` | A *Mispredict element* occurred after the *Cancel element*. |

</div>

###### Additional information

For more information about the decoding of this packet see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-6-Use-of-the-Embedded-Trace-and-Trace-Buffer-Extensions/-K10-6-2-Stage-1--parsing-the-byte-stream?lang=en#ete_pseudocode_cancelformat1packet" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-6-Use-of-the-Embedded-Trace-and-Trace-Buffer-Extensions/-K10-6-2-Stage-1--parsing-the-byte-stream?lang=en#ete_pseudocode_cancelformat1packet">CancelFormat1Packet()</a>.
