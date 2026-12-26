##### ​C8.2.710
SSUBLTB

##### C8.2.710 SSUBLTB

Signed subtract long (top - bottom)

This instruction subtracts the even-numbered signed elements of the second source vector from the odd-numbered signed elements of the first source vector, and places the results in the overlapping double-width elements of the destination vector. This instruction is unpredicated.

###### SVE2

###### (FEAT_SVE2 \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89a67?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89a67" />

</div>

###### Encoding

<div>

    SSUBLTB  <Zd>.<T>, <Zn>.<Tb>, <Zm>.<Tb>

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
    let d : integer = UInt(Zd);
    let sel1 : integer{} = 1;
    let sel2 : integer{} = 0;
    let unsigned : boolean = FALSE;

</div>

###### Assembler Symbols

\<Zd\>  
<a href="" id="isa_ssubltb_z_zz_zd">​</a>

Is the name of the destination scalable vector register, encoded in the “Zd” field.

<!-- -->

\<T\>  
<a href="" id="isa_ssubltb_z_zz_t__78">​</a>

Is the size specifier, encoded in “size”:

| **size** | **\<T\>**  |
|----------|------------|
| `00`     | `RESERVED` |
| `01`     | `H`        |
| `10`     | `S`        |
| `11`     | `D`        |

<!-- -->

\<Zn\>  
<a href="" id="isa_ssubltb_z_zz_zn__2">​</a>

Is the name of the first source scalable vector register, encoded in the “Zn” field.

<!-- -->

\<Tb\>  
<a href="" id="isa_ssubltb_z_zz_tb__10">​</a>

Is the size specifier, encoded in “size”:

| **size** | **\<Tb\>** |
|----------|------------|
| `00`     | `RESERVED` |
| `01`     | `B`        |
| `10`     | `H`        |
| `11`     | `S`        |

<!-- -->

\<Zm\>  
<a href="" id="isa_ssubltb_z_zz_zm">​</a>

Is the name of the second source scalable vector register, encoded in the “Zm” field.

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let elements : integer{} = VL DIV esize;
    let operand1 : bits(VL) = Z{VL}(n);
    let operand2 : bits(VL) = Z{VL}(m);
    var result : bits(VL);
    for e = 0 to elements-1 do
        let op1elt : bits(esize DIV 2) = GetElem{esize DIV 2, VL}(operand1, 2*e + sel1);
        let op2elt : bits(esize DIV 2) = GetElem{esize DIV 2, VL}(operand2, 2*e + sel2);
        let element1 : integer = if unsigned then UInt(op1elt) else SInt(op1elt);
        let element2 : integer = if unsigned then UInt(op2elt) else SInt(op2elt);
        let res : integer = element1 - element2;
        result = SetElem{VL, esize}(result, e, res[esize-1:0]);
    end;
    Z{VL}(d) = result;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
