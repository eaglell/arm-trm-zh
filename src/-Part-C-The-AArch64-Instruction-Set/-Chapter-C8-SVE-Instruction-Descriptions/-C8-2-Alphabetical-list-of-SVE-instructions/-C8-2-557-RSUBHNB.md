##### ​C8.2.557
RSUBHNB

##### C8.2.557 RSUBHNB

Rounding subtract narrow high part (bottom)

This instruction subtracts each vector element of the second source vector from the corresponding vector element in the first source vector, and places the most significant rounded half of the result in the even-numbered half-width destination elements, while setting the odd-numbered half-width destination elements to zero. This instruction is unpredicated.

###### SVE2

###### (FEAT_SVE2 \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89c93?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89c93" />

</div>

###### Encoding

<div>

    RSUBHNB  <Zd>.<T>, <Zn>.<Tb>, <Zm>.<Tb>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE2) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    if size == ‘00’ then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 8 << UInt(size);
    let n : integer = UInt(Zn);
    let m : integer = UInt(Zm);
    let d : integer = UInt(Zd);

</div>

###### Assembler Symbols

\<Zd\>  
<a href="" id="isa_rsubhnb_z_zz_zd">​</a>

Is the name of the destination scalable vector register, encoded in the “Zd” field.

<!-- -->

\<T\>  
<a href="" id="isa_rsubhnb_z_zz_t__8">​</a>

Is the size specifier, encoded in “size”:

| **size** | **\<T\>**  |
|----------|------------|
| `00`     | `RESERVED` |
| `01`     | `B`        |
| `10`     | `H`        |
| `11`     | `S`        |

<!-- -->

\<Zn\>  
<a href="" id="isa_rsubhnb_z_zz_zn__2">​</a>

Is the name of the first source scalable vector register, encoded in the “Zn” field.

<!-- -->

\<Tb\>  
<a href="" id="isa_rsubhnb_z_zz_tb">​</a>

Is the size specifier, encoded in “size”:

| **size** | **\<Tb\>** |
|----------|------------|
| `00`     | `RESERVED` |
| `01`     | `H`        |
| `10`     | `S`        |
| `11`     | `D`        |

<!-- -->

\<Zm\>  
<a href="" id="isa_rsubhnb_z_zz_zm">​</a>

Is the name of the second source scalable vector register, encoded in the “Zm” field.

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let elements : integer{} = VL DIV esize;
    let operand1 : bits(VL) = Z{VL}(n);
    let operand2 : bits(VL) = Z{VL}(m);
    var result : bits(VL) = Zeros{VL};
    let halfesize : integer{} = esize DIV 2;
    for e = 0 to elements-1 do
        let element1 : integer = UInt(GetElem{esize, VL}(operand1, e));
        let element2 : integer = UInt(GetElem{esize, VL}(operand2, e));
        let res : integer = ((element1 - element2) + 1 << (halfesize - 1)) >> halfesize;
        result = SetElem{VL, halfesize}(result, 2*e + 0, res[halfesize-1:0]);
        result = SetElem{VL, halfesize}(result, 2*e + 1, Zeros{halfesize}());
    end;
    Z{VL}(d) = result;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
