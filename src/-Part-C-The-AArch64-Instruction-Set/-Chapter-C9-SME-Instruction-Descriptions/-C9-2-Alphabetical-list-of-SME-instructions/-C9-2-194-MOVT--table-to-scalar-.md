##### ​C9.2.194 MOVT
(table to scalar)

##### C9.2.194 MOVT (table to scalar)

Move 8 bytes from ZT0 to general-purpose register

This instruction moves 8 bytes to a general-purpose register from the ZT0 register at the byte offset specified by the immediate index. This instruction is <span class="small">UNDEFINED</span> in Non-debug state.

###### SME2

###### (FEAT_SME2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ab84?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ab84" />

</div>

###### Encoding

<div>

    MOVT  <Xt>, ZT0[<offs>]

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME2) || !Halted() then EndOfDecode(Decode_UNDEF); end;
    let t : integer = UInt(Rt);
    let offset : integer{} = UInt(o3);

</div>

###### Assembler Symbols

\<Xt\>  
<a href="" id="isa_movt_r_zt_xt__3">​</a>

Is the 64-bit name of the general-purpose register to be transferred, encoded in the “Rt” field.

<!-- -->

\<offs\>  
<a href="" id="isa_movt_r_zt_offs__8">​</a>

Is the immediate byte offset, a multiple of 8 in the range of 0 to 56, encoded in the “o3” field as \<offs\>/8.

###### Operation

<div>

    CheckSMEEnabled();
    CheckSMEZT0Enabled();
    let operand : bits(512) = ZT0{512}();
    X{64}(t) = GetElem{64, 512}(operand, offset);

</div>
