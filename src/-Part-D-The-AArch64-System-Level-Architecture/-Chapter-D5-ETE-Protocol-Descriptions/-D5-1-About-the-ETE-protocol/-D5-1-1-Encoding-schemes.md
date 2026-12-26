##### ​D5.1.1
Encoding schemes

##### D5.1.1 Encoding schemes

###### D5.1.1.1 Field encodings

<div class="documents-inline-definition-list">

I <sub>TGRRZ</sub>  
<div id="tgrrz">

Bit Replacement:  
The packet outputs bits which update a piece of state. Bits output by the packet replace only those bits in the piece of state. Bits not output by the packet remain unchanged in the piece of state.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>NKPMZ</sub>  
<div id="nkpmz">

Unsigned LE128n:  
The data is encoded as an unsigned number. The least significant bits of the number are output in the least significant bits of the packet. Bits not output by the packet are `0`.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>WYBBG</sub>  
<div id="wybbg">

POD:  
The encoding is specific to the packet.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>QXHHT</sub>  
<div id="qxhht">

Unary code:  
The sequence for this variable is one of the following:

- A 0.

- A number of 1s followed by a 0.

- All 1s for the size of the variable, as defined by the packet.

For example, the permitted values for a 4-bit variable are:

- `0b0`.

- `0b10`.

- `0b110`.

- `0b1110`.

- `0b1111`.

</div>

</div>

###### D5.1.1.2 Instruction set encoding

<div class="documents-inline-definition-list">

R <sub>FXNDF</sub>  
<div id="fxndf">

For any virtual instruction address, the instruction set is output as a combination of the following two pieces of information:

- The SF bit encoded in Context packets.

- The sub_isa encoded by the type of the following groups of packets:

  - Target Address packets.

  - Exception packets.

  - Q packets.

  - Source Address packets.

The sub_isa indicates either:

- IS0.

- IS1.

<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D5-ETE-Protocol-Descriptions/-D5-1-About-the-ETE-protocol/-D5-1-1-Encoding-schemes?lang=en#tbl_mdtbl_isa_encodings" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D5-ETE-Protocol-Descriptions/-D5-1-About-the-ETE-protocol/-D5-1-1-Encoding-schemes?lang=en#tbl_mdtbl_isa_encodings">Table D5-1</a> indicates how the combination of the SF bit and sub_isa indicate the instruction set.

<div>

| SF Bit | sub_isa | Instruction Set |
|--------|---------|-----------------|
| `0b0`  | IS0     | AArch32 A32     |
| `0b0`  | IS1     | AArch32 T32     |
| `0b1`  | IS0     | AArch64 A64     |

Table D5-1 Instruction set encodings

</div>

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>WKMNL</sub>  
<div id="wkmnl">

The sub_isa also indicates the alignment of the virtual instruction addresses. <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D5-ETE-Protocol-Descriptions/-D5-1-About-the-ETE-protocol/-D5-1-1-Encoding-schemes?lang=en#tbl_mdtbl_isa_alignment" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D5-ETE-Protocol-Descriptions/-D5-1-About-the-ETE-protocol/-D5-1-1-Encoding-schemes?lang=en#tbl_mdtbl_isa_alignment">Table D5-2</a> indicates the alignment of each sub_isa.

<div>

| sub_isa | Alignment        |
|---------|------------------|
| IS0     | Word-aligned     |
| IS1     | Halfword-aligned |

Table D5-2 Virtual instruction address alignment

</div>

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>NSZMB</sub>  
<div id="nszmb">

The following packets encode the sub_isa:

- Exception Short Address IS0 Packet.

- Exception Short Address IS1 Packet.

- Exception 32-bit Address IS0 Packet.

- Exception 32-bit Address IS1 Packet.

- Exception 64-bit Address IS0 Packet.

- Exception 64-bit Address IS1 Packet.

- Exception 32-bit Address IS0 with Context Packet.

- Exception 32-bit Address IS1 with Context Packet.

- Exception 64-bit Address IS0 with Context Packet.

- Exception 64-bit Address IS1 with Context Packet.

- Target Address Short IS0 Packet.

- Target Address Short IS1 Packet.

- Target Address 32-bit IS0 Packet.

- Target Address 32-bit IS1 Packet.

- Target Address 64-bit IS0 Packet.

- Target Address 64-bit IS1 Packet.

- Target Address with Context 32-bit IS0 Packet.

- Target Address with Context 32-bit IS1 Packet.

- Target Address with Context 64-bit IS0 Packet.

- Target Address with Context 64-bit IS1 Packet.

- Source Address Short IS0 Packet.

- Source Address Short IS1 Packet.

- Source Address 32-bit IS0 Packet.

- Source Address 32-bit IS1 Packet.

- Source Address 64-bit IS0 Packet.

- Source Address 64-bit IS1 Packet.

- Q short address IS0 Packet.

- Q short address IS1 Packet.

- Q 32-bit address IS0 Packet.

- Q 32-bit address IS1 Packet.

</div>

</div>
