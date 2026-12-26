##### ​C9.2.195 MOVT
(scalar to table)

##### C9.2.195 MOVT (scalar to table)

Move 8 bytes from general-purpose register to ZT0

This instruction moves 8 bytes to the ZT0 register at the byte offset specified by the immediate index from a general-purpose register. This instruction is <span class="small">UNDEFINED</span> in Non-debug state.

###### SME2

###### (FEAT_SME2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aa5d?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aa5d" />

</div>

###### Encoding

<div>

    MOVT  ZT0[<offs>], <Xt>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME2) || !Halted() then EndOfDecode(Decode_UNDEF); end;
    let t : integer = UInt(Rt);
    let offset : integer{} = UInt(o3);

</div>

###### Assembler Symbols

\<offs\>  
<a href="" id="isa_movt_zt_r_offs__8">​</a>

Is the immediate byte offset, a multiple of 8 in the range of 0 to 56, encoded in the “o3” field as \<offs\>/8.

<!-- -->

\<Xt\>  
<a href="" id="isa_movt_zt_r_xt__3">​</a>

Is the 64-bit name of the general-purpose register to be transferred, encoded in the “Rt” field.

###### Operation

<div>

    CheckSMEEnabled();
    CheckSMEZT0Enabled();
    var result : bits(512) = ZT0{512}();
    let element : bits(64) = X{64}(t);
    result = SetElem{512, 64}(result, offset, element);
    ZT0{512}() = result;

</div>
