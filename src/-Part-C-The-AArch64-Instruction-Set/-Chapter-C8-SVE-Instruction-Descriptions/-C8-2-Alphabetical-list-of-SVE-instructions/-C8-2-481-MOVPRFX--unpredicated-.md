##### ​C8.2.481
MOVPRFX (unpredicated)

##### C8.2.481 MOVPRFX (unpredicated)

Move prefix (unpredicated)

This instruction is a hint to hardware that the instruction may be combined with the destructive instruction that follows it in program order to create a single constructive operation. This instruction is also permitted to be implemented as a discrete vector copy, and the result of executing the pair of instructions with or without combining is identical. The choice of combined versus discrete operation may vary dynamically.

Although the operation of the instruction is defined as a simple unpredicated vector copy, it is required that the prefixed instruction at PC+4 must be an SVE destructive binary or ternary instruction encoding, or a unary operation with merging predication, but excluding other `MOVPRFX` instructions. The prefixed instruction must specify the same destination vector as the `MOVPRFX` instruction. The prefixed instruction must not use the destination register in any other operand position, even if they have different names but refer to the same architectural register state. Any other use is <span class="small">UNPREDICTABLE</span>.

###### SVE

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ab94?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ab94" />

</div>

###### Encoding

<div>

    MOVPRFX  <Zd>, <Zn>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let n : integer = UInt(Zn);
    let d : integer = UInt(Zd);

</div>

###### Assembler Symbols

\<Zd\>  
<a href="" id="isa_movprfx_z_z_zd">​</a>

Is the name of the destination scalable vector register, encoded in the “Zd” field.

<!-- -->

\<Zn\>  
<a href="" id="isa_movprfx_z_z_zn">​</a>

Is the name of the source scalable vector register, encoded in the “Zn” field.

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let result : bits(VL) = Z{VL}(n);
    Z{VL}(d) = result;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
