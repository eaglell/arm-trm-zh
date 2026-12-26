##### ​C9.2.196 MOVT
(vector to table)

##### C9.2.196 MOVT (vector to table)

Move vector register to ZT0

This instruction copies the source vector register to ZT0 at the vector length offset specified by the immediate index. When the index is zero, the instruction writes zeros to the most significant (512-VL) bits of the ZT0 register. When the index is not zero, the unindexed portions of ZT0 remain unchanged.

This instruction is unpredicated.

###### SME2

###### (FEAT_SME_LUTv2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a2e5?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a2e5" />

</div>

###### Encoding

<div>

    MOVT  ZT0{[<offs>, MUL VL]}, <Zt>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME_LUTv2) then EndOfDecode(Decode_UNDEF); end;
    let t : integer = UInt(Zt);
    let imm : integer{} = UInt(o2);

</div>

###### Assembler Symbols

\<offs\>  
<a href="" id="isa_movt_zt_z_offs__9">​</a>

Is the vector length offset, in the range 0 to 3, defaulting to 0 when omitted, encoded in the “o2” field.

<!-- -->

\<Zt\>  
<a href="" id="isa_movt_zt_z_zt">​</a>

Is the name of the scalable vector register to be transferred, encoded in the “Zt” field.

###### Operation

<div>

    CheckStreamingSVEEnabled();
    CheckSMEZT0Enabled();
    let VL : integer{} = CurrentVL();
    let tsize : integer{} = (if VL <= 512 then VL else 512) as integer{128, 256, 512};
    let offset : integer{} = imm MOD (512 DIV tsize);
    var result : bits(512) = if imm == 0 then Zeros{512} else ZT0{512}();
    result = SetElem{512, tsize}(result, offset, Z{VL}(t)[tsize-1:0]);
    ZT0{512}() = result;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
