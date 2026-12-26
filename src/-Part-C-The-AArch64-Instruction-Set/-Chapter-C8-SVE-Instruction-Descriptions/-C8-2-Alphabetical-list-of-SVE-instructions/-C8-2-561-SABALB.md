##### ​C8.2.561
SABALB

##### C8.2.561 SABALB

Signed absolute difference and accumulate long (bottom)

This instruction calculates the absolute difference between even-numbered signed integer values in elements of the first source vector and the corresponding elements of the second source vector, and destructively adds the results to the overlapping double-width elements of the addend vector. This instruction is unpredicated.

###### SVE2

###### (FEAT_SVE2 \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8add0?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8add0" />

</div>

###### Encoding

<div>

    SABALB  <Zda>.<T>, <Zn>.<Tb>, <Zm>.<Tb>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE2) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    if size == ‘00’ then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 8 << UInt(size);
    let n : integer = UInt(Zn);
    let m : integer = UInt(Zm);
    let da : integer = UInt(Zda);

</div>

###### Assembler Symbols

\<Zda\>  
<a href="" id="isa_sabalb_z_zzz_zda">​</a>

Is the name of the third source and destination scalable vector register, encoded in the “Zda” field.

<!-- -->

\<T\>  
<a href="" id="isa_sabalb_z_zzz_t__77">​</a>

Is the size specifier, encoded in “size”:

| **size** | **\<T\>**  |
|----------|------------|
| `00`     | `RESERVED` |
| `01`     | `H`        |
| `10`     | `S`        |
| `11`     | `D`        |

<!-- -->

\<Zn\>  
<a href="" id="isa_sabalb_z_zzz_zn__2">​</a>

Is the name of the first source scalable vector register, encoded in the “Zn” field.

<!-- -->

\<Tb\>  
<a href="" id="isa_sabalb_z_zzz_tb__9">​</a>

Is the size specifier, encoded in “size”:

| **size** | **\<Tb\>** |
|----------|------------|
| `00`     | `RESERVED` |
| `01`     | `B`        |
| `10`     | `H`        |
| `11`     | `S`        |

<!-- -->

\<Zm\>  
<a href="" id="isa_sabalb_z_zzz_zm">​</a>

Is the name of the second source scalable vector register, encoded in the “Zm” field.

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let elements : integer{} = VL DIV esize;
    let operand1 : bits(VL) = Z{VL}(n);
    let operand2 : bits(VL) = Z{VL}(m);
    var result : bits(VL) = Z{VL}(da);
    for e = 0 to elements-1 do
        let op1elt : bits(esize DIV 2) = GetElem{esize DIV 2, VL}(operand1, 2*e + 0);
        let element1 : integer = SInt(op1elt);
        let op2elt : bits(esize DIV 2) = GetElem{esize DIV 2, VL}(operand2, 2*e + 0);
        let element2 : integer = SInt(op2elt);
        let absdiff : bits(esize) = Abs(element1 - element2)[esize-1:0];
        let res : bits(esize) = GetElem{esize, VL}(result, e);
        result = SetElem{VL, esize}(result, e, res + absdiff);
    end;
    Z{VL}(da) = result;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.

This instruction might be immediately preceded in program order by a `MOVPRFX` instruction. The `MOVPRFX` must conform to all of the following requirements, otherwise the behavior of the `MOVPRFX` and this instruction is <span class="small">CONSTRAINED UNPREDICTABLE</span>:

- The `MOVPRFX` must be unpredicated.
- The `MOVPRFX` must specify the same destination register as this instruction.
- The destination register must not refer to architectural register state referenced by any other source operand register of this instruction.
