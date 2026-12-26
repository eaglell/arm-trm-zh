##### ​D5.3.2 Atom Format 1 Packet

##### D5.3.2 Atom Format 1 Packet

Purpose  
Indicates one *Atom element*.

Configurations  
All.

###### Packet Layout

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure D5-2 Atom Format 1 Packet</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89959?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89959" alt="Atom Format 1 Packet" />

</div>

###### Field descriptions

A  
Indicates a single *Atom element*.

The encoding for this field is POD.

<div>

| A     | Description           |
|-------|-----------------------|
| `0b0` | One N *Atom element*. |
| `0b1` | One E *Atom element*. |

</div>

###### Additional information

For more information about the decoding of this packet see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-6-Use-of-the-Embedded-Trace-and-Trace-Buffer-Extensions/-K10-6-2-Stage-1--parsing-the-byte-stream?lang=en#ete_pseudocode_atomformat1packet" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-6-Use-of-the-Embedded-Trace-and-Trace-Buffer-Extensions/-K10-6-2-Stage-1--parsing-the-byte-stream?lang=en#ete_pseudocode_atomformat1packet">AtomFormat1Packet()</a>.

For more information about the generation of this packet see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-5-About-the-ETE-trace-unit/-D4-5-12-Compression?lang=en#ete_atom_packing" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-5-About-the-ETE-trace-unit/-D4-5-12-Compression?lang=en#ete_atom_packing">Atom packing</a>.
