##### ​C8.2.96
CADD

##### C8.2.96 CADD

Complex integer add

This instruction adds the real and imaginary components of the integral complex numbers from the first source vector to the complex numbers from the second source vector that have first been rotated by 90 or 270 degrees in the direction from the positive real axis towards the positive imaginary axis, when considered in polar representation, equivalent to multiplying the complex numbers in the second source vector by ±j beforehand. The results are destructively placed in the corresponding elements of the first source vector. This instruction is unpredicated.

Each complex number is represented in a vector register as an even/odd pair of elements with the real part in the even-numbered element and the imaginary part in the odd-numbered element.

###### SVE2

###### (FEAT_SVE2 \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b21b?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b21b" />

</div>

###### Encoding

<div>

    CADD  <Zdn>.<T>, <Zdn>.<T>, <Zm>.<T>, <const>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE2) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 8 << UInt(size);
    let m : integer = UInt(Zm);
    let dn : integer = UInt(Zdn);
    let sub_i : boolean = (rot == ‘0’);
    let sub_r : boolean = (rot == ‘1’);

</div>

###### Assembler Symbols

\<Zdn\>  
<a href="" id="isa_cadd_z_zz_zdn">​</a>

Is the name of the first source and destination scalable vector register, encoded in the “Zdn” field.

<!-- -->

\<T\>  
<a href="" id="isa_cadd_z_zz_t__3">​</a>

Is the size specifier, encoded in “size”:

| **size** | **\<T\>** |
|----------|-----------|
| `00`     | `B`       |
| `01`     | `H`       |
| `10`     | `S`       |
| `11`     | `D`       |

<!-- -->

\<Zm\>  
<a href="" id="isa_cadd_z_zz_zm">​</a>

Is the name of the second source scalable vector register, encoded in the “Zm” field.

<!-- -->

\<const\>  
<a href="" id="isa_cadd_z_zz_const__3">​</a>

Is the const specifier, encoded in “rot”:

| **rot** | **\<const\>** |
|---------|---------------|
| `0`     | `#90`         |
| `1`     | `#270`        |

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let pairs : integer{} = VL DIV (2 * esize);
    let operand1 : bits(VL) = Z{VL}(dn);
    let operand2 : bits(VL) = Z{VL}(m);
    var result : bits(VL);
    for p = 0 to pairs-1 do
        var acc_r : integer = SInt(GetElem{esize, VL}(operand1, 2 * p + 0));
        var acc_i : integer = SInt(GetElem{esize, VL}(operand1, 2 * p + 1));
        let elt2_r : integer = SInt(GetElem{esize, VL}(operand2, 2 * p + 0));
        let elt2_i : integer = SInt(GetElem{esize, VL}(operand2, 2 * p + 1));
        if sub_i then
            acc_r = acc_r - elt2_i;
            acc_i = acc_i + elt2_r;
        end;
        if sub_r then
            acc_r = acc_r + elt2_i;
            acc_i = acc_i - elt2_r;
        end;
        result = SetElem{VL, esize}(result, 2 * p + 0, acc_r[esize-1:0]);
        result = SetElem{VL, esize}(result, 2 * p + 1, acc_i[esize-1:0]);
    end;
    Z{VL}(dn) = result;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.

This instruction might be immediately preceded in program order by a `MOVPRFX` instruction. The `MOVPRFX` must conform to all of the following requirements, otherwise the behavior of the `MOVPRFX` and this instruction is <span class="small">CONSTRAINED UNPREDICTABLE</span>:

- The `MOVPRFX` must be unpredicated.
- The `MOVPRFX` must specify the same destination register as this instruction.
- The destination register must not refer to architectural register state referenced by any other source operand register of this instruction.
