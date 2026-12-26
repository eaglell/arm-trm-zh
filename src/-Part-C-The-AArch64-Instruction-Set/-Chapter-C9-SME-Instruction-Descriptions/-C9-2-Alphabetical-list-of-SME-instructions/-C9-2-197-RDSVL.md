##### ​C9.2.197
RDSVL

##### C9.2.197 RDSVL

Read multiple of Streaming SVE vector register size to scalar register

This instruction multiplies the Streaming SVE vector register size in bytes by an immediate in the range -32 to 31 and places the result in the 64-bit destination general-purpose register.

This instruction does not require the PE to be in Streaming SVE mode.

###### SME

###### (FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aee3?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aee3" />

</div>

###### Encoding

<div>

    RDSVL  <Xd>, #<imm>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME) then EndOfDecode(Decode_UNDEF); end;
    let d : integer = UInt(Rd);
    let imm : integer = SInt(imm6);

</div>

###### Assembler Symbols

\<Xd\>  
<a href="" id="isa_rdsvl_r_i_xd__2">​</a>

Is the 64-bit name of the destination general-purpose register, encoded in the “Rd” field.

<!-- -->

\<imm\>  
<a href="" id="isa_rdsvl_r_i_imm__28">​</a>

Is the signed immediate operand, in the range -32 to 31, encoded in the “imm6” field.

###### Operation

<div>

    CheckSMEEnabled();
    let SVL : integer = CurrentSVL();
    let len : integer = imm * (SVL DIV 8);
    X{64}(d) = len[63:0];

</div>
