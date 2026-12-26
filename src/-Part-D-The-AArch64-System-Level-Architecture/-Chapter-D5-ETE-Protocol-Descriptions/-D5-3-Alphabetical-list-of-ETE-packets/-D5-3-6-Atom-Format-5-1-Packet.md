##### ​D5.3.6 Atom Format 5.1 Packet

##### D5.3.6 Atom Format 5.1 Packet

Purpose  
Indicates five *Atom elements*.

Configurations  
All.

###### Packet Layout

<div class="documents-fignone">

<div>

<span class="documents-figcap">Figure D5-6 Atom Format 5.1 Packet</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e307104f53664ed897d5?token=" class="document-resource" data-document-resource-id="6b23e307104f53664ed897d5" alt="Atom Format 5.1 Packet" />

</div>

###### Element sequence

This packet encodes the following sequence:

1.  N *Atom element*.

2.  E *Atom element*.

3.  E *Atom element*.

4.  E *Atom element*.

5.  E *Atom element*.

###### Additional information

For more information about the decoding of this packet see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-6-Use-of-the-Embedded-Trace-and-Trace-Buffer-Extensions/-K10-6-2-Stage-1--parsing-the-byte-stream?lang=en#ete_pseudocode_atomformat5_1packet" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K10-Software-Usage-Examples/-K10-6-Use-of-the-Embedded-Trace-and-Trace-Buffer-Extensions/-K10-6-2-Stage-1--parsing-the-byte-stream?lang=en#ete_pseudocode_atomformat5_1packet">AtomFormat5_1Packet()</a>.

For more information about the generation of this packet see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-5-About-the-ETE-trace-unit/-D4-5-12-Compression?lang=en#ete_atom_packing" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-5-About-the-ETE-trace-unit/-D4-5-12-Compression?lang=en#ete_atom_packing">Atom packing</a>.
