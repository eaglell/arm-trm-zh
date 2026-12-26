##### ​D4.5.12 Compression

##### D4.5.12 Compression

<div class="documents-inline-definition-list">

I <sub>WVBMT</sub>  
<div id="wvbmt">

Additional compression of the trace byte stream is achieved by the following methods:

- Removing elements that can be implied by the trace analyzer:

  - Implying the existence of *Commit elements* based on the tracing of other elements.

  - Removing *Target Address elements* that can be calculated by the trace analyzer by analysis of previous traced PE execution.

- Combining multiple elements together into a single packet:

  - Combining *Atom elements* into a single packet.

  - Combining *Cancel elements* and *Mispredict elements* into a single packet.

</div>

</div>

###### D4.5.12.1 Implied commits

<div class="documents-inline-definition-list">

I <sub>BTGGX</sub>  
<div id="btggx">

The ETE trace protocol provides mechanisms to minimize the number of *Commit elements* which need to be explicitly output in the trace byte stream. When a *P0 element* is output in the trace byte stream, if the number of speculative *P0 elements* output exceeds TRCIDR8.MAXSPEC, then a *Commit element* is implied which resolves the oldest speculative *P0 element*.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>YKLRM</sub>  
<div id="yklrm">

The trace unit does not generate commit packets for *Commit elements* that have been implied by the trace protocol.

</div>

</div>

###### D4.5.12.2 Atom packing

<div class="documents-inline-definition-list">

I <sub>QMVNP</sub>  
<div id="qmvnp">

The ETE trace protocol provides packets which allow groups of consecutive *Atom elements* to be packed into a single trace packet. <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-5-About-the-ETE-trace-unit/-D4-5-12-Compression?lang=en#fig_mdfig_atom_packing" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-5-About-the-ETE-trace-unit/-D4-5-12-Compression?lang=en#fig_mdfig_atom_packing">Figure D4-15</a> shows the decision tree for generating the different formats of Atom packets.

<div id="fig_mdfig_atom_packing" class="documents-fignone">

<div>

<span class="documents-figcap">Figure D4-15 Atom packing</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8afaf?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8afaf" alt="Atom packing" />

</div>

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>XXSGS</sub>  
<div id="xxsgs">

Cancel Packets can indicate a number of *Atom elements* and the *Cancel element*.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>KWWHP</sub>  
<div id="kwwhp">

The Mispredict Packets can indicate a number of *Atom elements* and the *Mispredict element*.

</div>

</div>

###### D4.5.12.3 Address compression

<div class="documents-inline-definition-list">

I <sub>LFFCR</sub>  
<div id="lffcr">

The trace unit can remove program addresses from the trace stream. The trace analyzer can infer the addresses from the program image and previous history.

This includes the targets of direct *P0 instructions*, where the target address is encoded in the instruction itself.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>SJPYH</sub>  
<div id="sjpyh">

The trace unit retains the *Address information* of up to the last three addresses that were explicitly output in the trace protocol, as contained in:

- Target Address packets.

- Source Address packets.

- Exception packets.

- PE Reset packets.

- Q packets.

<!-- -->

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>SXNYK</sub>  
<div id="sxnyk">

The explicitly output addresses that the trace unit retains are known as the address history buffer.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>LPYRK</sub>  
<div id="lpyrk">

For optimized trace protocol efficiency, Arm recommends that the address history buffer is three entries deep.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>LMHFW</sub>  
<div id="lmhfw">

When any of the following packets are generated, the trace unit pushes the address value and sub_isa to the address history buffer:

- Target Address packet.

- Source Address packet.

- Q packet that implies a *Target Address element*.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>CMCRT</sub>  
<div id="cmcrt">

When an Exception packet is generated, the trace unit pushes the preferred exception return address value and sub_isa to the address history buffer.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>FPDFJ</sub>  
<div id="fpdfj">

When a PE Reset packet is generated with an <span class="small">UNKNOWN</span> address, the trace unit pushes an address value of `0x0` and sub_isa of IS0 to the address history buffer.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>BPRDC</sub>  
<div id="bprdc">

When a Target Address packet is generated, the trace unit uses the address history buffer to identify when a Target Address Exact Match packet can be used. When a Target Address Exact Match packet cannot be used, the most recent entry in the address history buffer is used for the Target Address packet selection.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>GWKFD</sub>  
<div id="gwkfd">

When a Source Address packet is generated, the trace unit uses the address history buffer to identify when a Source Address Exact Match packet can be used. When a Source Address Exact Match packet cannot be used, the most recent entry in the address history buffer is used for the Source Address packet selection.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>YLXFK</sub>  
<div id="ylxfk">

When an Exception packet is generated, the trace unit uses the address history buffer to identify when an Exception Exact Match Address packet can be used. When an Exception Exact Match Address packet cannot be used, the most recent entry in the address history buffer is used for the Exception Address packet selection.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>YCMCG</sub>  
<div id="ycmcg">

When a Q packet is generated which implies a *Target Address element*, the trace unit uses the address history buffer to identify when a Q with Exact Match Address packet can be used. When a Q with Exact Match Address packet cannot be used, the most recent entry in the address history buffer is used for the Q Address packet selection.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>BTWGD</sub>  
<div id="btwgd">

When a Trace Info packet is generated, the trace unit sets all entries of the address history buffer to have an address value of `0x0` and sub_isa of IS0.

</div>

</div>

###### D4.5.12.4 Return stack address matching

<div class="documents-inline-definition-list">

I <sub>NHWVZ</sub>  
<div id="nhwvz">

The trace unit might contain the optional return stack function. The return stack operates when Branch with Link instructions or indirect *P0 instructions* are taken, and provides a mechanism to allow the trace unit to remove certain *Target Address elements* from the trace element stream. The trace analyzer maintains an independent copy of the return stack which is used to determine when *Target Address elements* have been removed and then infer the target of indirect *P0 instructions*.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>HNDJJ</sub>  
<div id="hndjj">

The depth of the return stack is <span class="small">IMPLEMENTATION DEFINED</span> from 0 to 15 entries.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>BLYHW</sub>  
<div id="blyhw">

For optimized trace protocol efficiency, Arm recommends the trace unit implements the return stack with at least 3 entries.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>HFCTC</sub>  
<div id="hfctc">

While TRCCONFIGR.RS is 1, when a Branch with Link instruction is predicted as taken and is traced, the trace unit pushes the following *Address information* to the return stack:

- The instruction address + the instruction size, that is, the return address for the Branch with Link instruction.

- The sub_isa from the instruction set encoding.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>ZKTHK</sub>  
<div id="zkthk">

When a return stack push occurs, all existing entries are shifted down one place on the return stack and the new entry is pushed to the top entry of the return stack.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>ZSVDQ</sub>  
<div id="zsvdq">

While the return stack is full, when a return stack push occurs, the oldest entry on the return stack is discarded.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>FFXPW</sub>  
<div id="ffxpw">

When a Branch with Link instruction is predicted as taken and traced with an E *Atom element*, when a return stack push occurs, the trace unit pushes to the return stack, even if the prediction is incorrect and is subsequently corrected to an N *Atom element*.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>NYHFH</sub>  
<div id="nyhfh">

When a Branch with Link instruction is predicted as not taken and traced with an N *Atom element*, the trace unit does not push to the return stack, even if the prediction is incorrect and is subsequently corrected to an E *Atom element*.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>GVLKJ</sub>  
<div id="gvlkj">

When a Branch with Link instruction is implied by a *Q element*, the trace unit does not push to the return stack.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>WRXCW</sub>  
<div id="wrxcw">

When a Branch with Link instruction is executed in a branch broadcasting region, the trace unit does not push to the return stack.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>FVRPZ</sub>  
<div id="fvrpz">

When a Branch with Link instruction is speculatively executed and generates an E *Atom element*, if that *Atom element* is subsequently canceled by a *Cancel element* then any corresponding entry on the trace unit return stack must be popped from the trace unit return stack.

> #### Note
>
> Discarding the entire contents of the trace unit return stack meets this obligation.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>QHSBN</sub>  
<div id="qhsbn">

When an indirect *P0 instruction* is taken and traced, and the *Address information* in the resultant *Target Address element* matches the address and sub_isa on the top of the return stack, the trace unit performs a return stack pop.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>HTKJS</sub>  
<div id="htkjs">

When a return stack pop occurs, both of the following occur:

- The trace unit discards the *Target Address element* that matches the address and sub_isa on the top of the return stack.

- The trace unit removes the top entry of the return stack, and shifts each older entry up one position.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>WBCJG</sub>  
<div id="wbcjg">

When an indirect *P0 instruction* is implied by a *Q element*, the trace unit does not perform a return stack pop.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>BCWSQ</sub>  
<div id="bcwsq">

When an indirect *P0 instruction* is taken, it is possible that the target address is predicted incorrectly by the PE.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>YMRGB</sub>  
<div id="ymrgb">

When the target address of a taken indirect *P0 instruction* is incorrectly predicted, and the incorrect target address is traced with a *Target Address element*, the trace unit corrects the incorrect address by generating a new *Target Address element* with the correct target address, and neither of the target addresses cause a return stack pop.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>GBHNP</sub>  
<div id="gbhnp">

When the target address of a taken indirect *P0 instruction* is incorrectly predicted, and the incorrect target address matches the top entry of the return stack, the trace unit subsequently generates a *Target Address element* with the correct target address, and neither of the target addresses cause a return stack pop.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>ZCCBS</sub>  
<div id="zccbs">

When the final status of the *Atom element* corresponding to an indirect *P0 instruction* is E, including when one or more Mispredict elements change the status of the *Atom element*, the trace unit performs a return stack pop.

> #### Note
>
> A return stack push only occurs if the initial *Atom element* state for the Branch with Link instruction is E. Conversely, a return stack pop only occurs if the final *Atom element* state for the indirect *P0 instruction* is E.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>SLDXR</sub>  
<div id="sldxr">

When an instruction that is both a Branch with Link instruction and an indirect *P0 instruction* is executed, the trace unit performs the following actions on the return stack, in order:

1.  Determine whether a return stack push is possible and push if required.

2.  Determine whether a return stack pop is possible and pop if required.

> #### Note
>
> Some Arm trace architectures use a different order of operations.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>SBZJB</sub>  
<div id="sbzjb">

When any of the following occur, the trace unit discards the contents of the return stack:

- The trace unit generates a *Trace Info element*.

- The trace unit generates a *Trace On element*.

- The PE enters a branch broadcasting region.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>XRQHQ</sub>  
<div id="xrqhq">

A trace unit might discard the contents of the return stack at any time.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>DCNGF</sub>  
<div id="dcngf">

When the return stack contents are discarded, there is no requirement for the trace analyzer to be aware that this discard operation has occurred. This is because even though the contents of the trace unit return stack are discarded, there are no adverse consequences if the contents of the trace analyzer return stack are retained, but never used.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>GZSSX</sub>  
<div id="gzssx">

After a *Trace Info element*, a *Target Address element* and a *Context element* are required but might not be generated immediately. If the *Target Address element* and the *Context element* are not generated before the next *P0 element*, then any Branch with Link instructions must not push on to the return stack until both the *Target Address element* and the *Context element* have been generated.

> #### Note
>
> This restriction prevents the trace unit from performing return stack pushes for instructions that the trace analyzer cannot analyze, because it is not yet fully synchronized.

</div>

</div>

###### D4.5.12.5 Timestamp value compression

<div class="documents-inline-definition-list">

I <sub>GYYNG</sub>  
<div id="gyyng">

The trace analyzer maintains a copy of the last *Timestamp element* value broadcast. The *Timestamp element* value might be compressed relative to the last value and only the bits that have changed need to be encoded.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>GPGQQ</sub>  
<div id="gpgqq">

When a Trace Info packet is generated, the trace unit sets its maintained value of the last *Timestamp element* to zero, and when the trace unit generates a subsequent Timestamp packet the value is compressed relative to this new zero value. This means that the first Timestamp packet after a Trace Info packet contains all nonzero bits of the Timestamp value.

</div>

</div>
