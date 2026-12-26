##### ​C8.2.950
WRFFR

##### C8.2.950 WRFFR

Write the first-fault register

This instruction reads the source predicate register, and writes the value in the register to the first-fault register (`FFR`). This instruction is intended to restore a saved `FFR` and is not recommended for general use by applications.

This instruction requires that the source predicate contains a monotonic predicate value, in which starting from bit 0 there are zero or more 1 bits, followed only by 0 bits in any remaining bit positions. If the source is not a monotonic predicate value, then the resulting value in the `FFR` will be <span class="small">UNPREDICTABLE</span>. It is not possible to generate a non-monotonic value in `FFR` when using `SETFFR` followed by first-fault or non-fault loads.

This instruction is illegal when executed in Streaming SVE mode, unless FEAT_SME_FA64 is implemented and enabled.

###### SVE

###### (FEAT_SVE)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a759?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a759" />

</div>

###### Encoding

<div>

    WRFFR  <Pn>.B

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) then EndOfDecode(Decode_UNDEF); end;
    let n : integer = UInt(Pn);

</div>

###### Assembler Symbols

\<Pn\>  
<a href="" id="isa_wrffr_f_p_pn__3">​</a>

Is the name of the source scalable predicate register, encoded in the “Pn” field.

###### Operation

<div>

    CheckNonStreamingSVEEnabled();
    let VL : integer{} = CurrentVL();
    let PL : integer{} = VL DIV 8;
    let operand : bits(PL) = P{PL}(n);
    let hsb : integer{} = HighestSetBit(operand);
    if hsb < 0 || IsOnes(operand[hsb:0]) then
        FFR{PL}() = operand;
    else // not a monotonic predicate
        FFR{PL}() = ARBITRARY : bits(PL);
    end;

</div>
