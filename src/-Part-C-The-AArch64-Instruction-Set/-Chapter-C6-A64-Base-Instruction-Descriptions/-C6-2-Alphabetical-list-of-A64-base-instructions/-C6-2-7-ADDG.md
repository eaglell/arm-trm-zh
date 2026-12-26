##### ​C6.2.7 ADDG

##### C6.2.7 ADDG

Add with tag

This instruction adds an immediate value scaled by the Tag Granule to the address in the source register, modifies the Logical Address Tag of the address using an immediate value, and writes the result to the destination register. Tags specified in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-52-GCR-EL1--Tag-Control-Register-?lang=en#reg_aarch64_gcr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-52-GCR-EL1--Tag-Control-Register-?lang=en#reg_aarch64_gcr_el1">GCR_EL1</a>.Exclude are excluded from the possible outputs when modifying the Logical Address Tag.

###### Integer

###### (FEAT_MTE)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8acee?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8acee" />

</div>

###### Encoding

<div>

    ADDG  <Xd|SP>, <Xn|SP>, #<uimm6>, #<uimm4>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_MTE) then EndOfDecode(Decode_UNDEF); end;
    let d : integer{} = UInt(Rd);
    let n : integer{} = UInt(Rn);
    let tag_offset : bits(4) = imm4;
    let offset : bits(64) = LSL(ZeroExtend{64}(imm6), LOG2_TAG_GRANULE);

</div>

###### Assembler Symbols

\<Xd\|SP\>  
<a href="" id="isa_addg_xdsp_option">​</a>

Is the 64-bit name of the destination general-purpose register or stack pointer, encoded in the “Rd” field.

<!-- -->

\<Xn\|SP\>  
<a href="" id="isa_addg_xnsp_option__3">​</a>

Is the 64-bit name of the source general-purpose register or stack pointer, encoded in the “Rn” field.

<!-- -->

\<uimm6\>  
<a href="" id="isa_addg_uimm6">​</a>

Is an unsigned immediate, a multiple of 16 in the range 0 to 1008, encoded in the “imm6” field.

<!-- -->

\<uimm4\>  
<a href="" id="isa_addg_uimm4">​</a>

Is an unsigned immediate, in the range 0 to 15, encoded in the “imm4” field.

###### Operation

<div>

    let operand1 : bits(64) = if n == 31 then SP{64}() else X{64}(n);
    let start_tag : bits(4) = AArch64_AllocationTagFromAddress(operand1);
    let exclude : bits(16) = GCR_EL1().Exclude;
    let rtag : bits(4) = AArch64_ChooseNonExcludedTagOrZero(start_tag, tag_offset, exclude);
    var result : bits(64);
    (result, -) = AddWithCarry{64}(operand1, offset, ‘0’);
    result = AArch64_AddressWithAllocationTag(result, rtag);
    if d == 31 then
        SP{64}() = result;
    else
        X{64}(d) = result;
    end;

</div>
