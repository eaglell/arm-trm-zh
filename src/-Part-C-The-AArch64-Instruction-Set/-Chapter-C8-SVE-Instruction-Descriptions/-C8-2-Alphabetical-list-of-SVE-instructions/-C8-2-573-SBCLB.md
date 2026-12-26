##### ​C8.2.573
SBCLB

##### C8.2.573 SBCLB

Subtract with carry long (bottom)

This instruction subtracts the even-numbered elements of the first source vector and the inverted 1-bit carry from the least-significant bit of the odd-numbered elements of the second source vector from the even-numbered elements of the destination and accumulator vector. The 1-bit carry output is placed in the corresponding odd-numbered element of the destination vector.

###### SVE2

###### (FEAT_SVE2 \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a4c1?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a4c1" />

</div>

###### Encoding

<div>

    SBCLB  <Zda>.<T>, <Zn>.<T>, <Zm>.<T>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE2) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 32 << UInt(sz);
    let n : integer = UInt(Zn);
    let m : integer = UInt(Zm);
    let da : integer = UInt(Zda);

</div>

###### Assembler Symbols

\<Zda\>  
<a href="" id="isa_sbclb_z_zzz_zda">​</a>

Is the name of the third source and destination scalable vector register, encoded in the “Zda” field.

<!-- -->

\<T\>  
<a href="" id="isa_sbclb_z_zzz_t__2">​</a>

Is the size specifier, encoded in “sz”:

| **sz** | **\<T\>** |
|--------|-----------|
| `0`    | `S`       |
| `1`    | `D`       |

<!-- -->

\<Zn\>  
<a href="" id="isa_sbclb_z_zzz_zn__2">​</a>

Is the name of the first source scalable vector register, encoded in the “Zn” field.

<!-- -->

\<Zm\>  
<a href="" id="isa_sbclb_z_zzz_zm">​</a>

Is the name of the second source scalable vector register, encoded in the “Zm” field.

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let pairs : integer{} = VL DIV (esize * 2);
    let operand : bits(VL) = Z{VL}(n);
    let carries : bits(VL) = Z{VL}(m);
    var result : bits(VL) = Z{VL}(da);
    for p = 0 to pairs-1 do
        let element1 : bits(esize) = GetElem{esize, VL}(result, 2*p + 0);
        let element2 : bits(esize) = GetElem{esize, VL}(operand, 2*p + 0);
        let carry_in : bit = GetElem{esize, VL}(carries, 2*p + 1)[0];
        let (res, nzcv) = AddWithCarry{esize}(element1, NOT element2, carry_in);
        let carry_out : bit = nzcv[1];
        result = SetElem{VL, esize}(result, 2*p + 0, res);
        result = SetElem{VL, esize}(result, 2*p + 1, ZeroExtend{esize}(carry_out));
    end;
    Z{VL}(da) = result;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.

This instruction might be immediately preceded in program order by a `MOVPRFX` instruction. The `MOVPRFX` must conform to all of the following requirements, otherwise the behavior of the `MOVPRFX` and this instruction is <span class="small">CONSTRAINED UNPREDICTABLE</span>:

- The `MOVPRFX` must be unpredicated.
- The `MOVPRFX` must specify the same destination register as this instruction.
- The destination register must not refer to architectural register state referenced by any other source operand register of this instruction.
