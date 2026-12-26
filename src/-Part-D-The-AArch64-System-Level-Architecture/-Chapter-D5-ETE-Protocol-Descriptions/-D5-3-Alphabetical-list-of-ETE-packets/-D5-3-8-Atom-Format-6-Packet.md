##### ​D5.3.8 Atom Format 6 Packet

##### D5.3.8 Atom Format 6 Packet

Purpose  
Indicates 3-23 E *Atom elements*, plus a subsequent E Atom or N *Atom element*.

Configurations  
All.

###### Packet Layout

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure D5-8 Atom Format 6 Packet</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8af0b?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8af0b" alt="Atom Format 6 Packet" />

</div>

###### Field descriptions

A  
Indicates an E *Atom element* or N *Atom element*, after the E *Atom elements* indicated by COUNT.

The encoding for this field is POD.

<div>

| A     | Description           |
|-------|-----------------------|
| `0b0` | One E *Atom element*. |
| `0b1` | One N *Atom element*. |

</div>

COUNT  
Indicates a number of E *Atom elements*. The number is 3 + COUNT. Permitted values of COUNT are `0b00000` to `0b10100`.

The encoding for this field is POD.

###### Additional information

For more information about the decoding of this packet see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-6-Use-of-the-Embedded-Trace-and-Trace-Buffer-Extensions/-K10-6-2-Stage-1--parsing-the-byte-stream?lang=en#ete_pseudocode_atomformat6packet" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-6-Use-of-the-Embedded-Trace-and-Trace-Buffer-Extensions/-K10-6-2-Stage-1--parsing-the-byte-stream?lang=en#ete_pseudocode_atomformat6packet">AtomFormat6Packet()</a>.

For more information about the generation of this packet see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-5-About-the-ETE-trace-unit/-D4-5-12-Compression?lang=en#ete_atom_packing" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-5-About-the-ETE-trace-unit/-D4-5-12-Compression?lang=en#ete_atom_packing">Atom packing</a>.
