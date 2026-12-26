##### ​C8.2.676
SQRSHRNT

##### C8.2.676 SQRSHRNT

Signed saturating rounding shift right narrow by immediate (top)

This instruction shifts each signed integer value in the source vector elements right by an immediate value, and places the rounded results in the odd-numbered half-width destination elements, leaving the even-numbered elements unchanged. Each result element is saturated to the half-width N-bit element’s signed integer range -2<sup>(N-1)</sup> to (2<sup>(N-1)</sup>)-1. The immediate shift amount is an unsigned value in the range 1 to number of bits per element. This instruction is unpredicated.

###### SVE2

###### (FEAT_SVE2 \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e30a104f53664ed8b2bf?token=" class="document-resource" data-document-resource-id="6b23e30a104f53664ed8b2bf" />

</div>

###### Encoding

<div>

    SQRSHRNT  <Zd>.<T>, <Zn>.<Tb>, #<const>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE2) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let tsize : bits(3) = tszh::tszl;
    if tsize == ‘000’ then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 8 << HighestSetBitNZ(tsize);
    let n : integer = UInt(Zn);
    let d : integer = UInt(Zd);
    let shift : integer = 2 * esize - UInt(tsize::imm3);

</div>

###### Assembler Symbols

\<Zd\>  
<a href="" id="isa_sqrshrnt_z_zi_zd">​</a>

Is the name of the destination scalable vector register, encoded in the “Zd” field.

<!-- -->

\<T\>  
<a href="" id="isa_sqrshrnt_z_zi_t__76">​</a>

Is the size specifier, encoded in “tszh:tszl”:

| **tszh** | **tszl** | **\<T\>**  |
|----------|----------|------------|
| `0`      | `00`     | `RESERVED` |
| `0`      | `01`     | `B`        |
| `0`      | `1x`     | `H`        |
| `1`      | `xx`     | `S`        |

<!-- -->

\<Zn\>  
<a href="" id="isa_sqrshrnt_z_zi_zn">​</a>

Is the name of the source scalable vector register, encoded in the “Zn” field.

<!-- -->

\<Tb\>  
<a href="" id="isa_sqrshrnt_z_zi_tb__8">​</a>

Is the size specifier, encoded in “tszh:tszl”:

| **tszh** | **tszl** | **\<Tb\>** |
|----------|----------|------------|
| `0`      | `00`     | `RESERVED` |
| `0`      | `01`     | `H`        |
| `0`      | `1x`     | `S`        |
| `1`      | `xx`     | `D`        |

<!-- -->

\<const\>  
<a href="" id="isa_sqrshrnt_z_zi_const__2">​</a>

Is the immediate shift amount, in the range 1 to number of bits per element, encoded in “tszh:tszl:imm3”.

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let elements : integer{} = VL DIV (2 * esize);
    let operand : bits(VL) = Z{VL}(n);
    var result : bits(VL) = Z{VL}(d);
    for e = 0 to elements-1 do
        let element : bits(2*esize) = GetElem{2*esize, VL}(operand, e);
        let res : integer = (SInt(element) + 1 << (shift-1)) >> shift;
        let narrowed : bits(esize) = SignedSat{esize}(res);
        result = SetElem{VL, esize}(result, 2*e + 1, narrowed);
    end;
    Z{VL}(d) = result;

</div>
