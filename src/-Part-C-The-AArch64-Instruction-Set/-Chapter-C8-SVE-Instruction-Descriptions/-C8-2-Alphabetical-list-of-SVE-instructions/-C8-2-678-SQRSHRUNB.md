##### ​C8.2.678
SQRSHRUNB

##### C8.2.678 SQRSHRUNB

Signed saturating rounding shift right narrow by immediate to unsigned integer (bottom)

This instruction shifts each signed integer value in the source vector elements right by an immediate value, and places the rounded results in the even-numbered half-width destination elements, while setting the odd-numbered elements to zero. Each result element is saturated to the half-width N-bit element’s unsigned integer range 0 to (2<sup>N</sup>)-1. The immediate shift amount is an unsigned value in the range 1 to number of bits per element. This instruction is unpredicated.

###### SVE2

###### (FEAT_SVE2 \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89ae3?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89ae3" />

</div>

###### Encoding

<div>

    SQRSHRUNB  <Zd>.<T>, <Zn>.<Tb>, #<const>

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
<a href="" id="isa_sqrshrunb_z_zi_zd">​</a>

Is the name of the destination scalable vector register, encoded in the “Zd” field.

<!-- -->

\<T\>  
<a href="" id="isa_sqrshrunb_z_zi_t__75">​</a>

Is the size specifier, encoded in “tszh:tszl”:

| **tszh** | **tszl** | **\<T\>**  |
|----------|----------|------------|
| `0`      | `00`     | `RESERVED` |
| `0`      | `01`     | `B`        |
| `0`      | `1x`     | `H`        |
| `1`      | `xx`     | `S`        |

<!-- -->

\<Zn\>  
<a href="" id="isa_sqrshrunb_z_zi_zn">​</a>

Is the name of the source scalable vector register, encoded in the “Zn” field.

<!-- -->

\<Tb\>  
<a href="" id="isa_sqrshrunb_z_zi_tb__7">​</a>

Is the size specifier, encoded in “tszh:tszl”:

| **tszh** | **tszl** | **\<Tb\>** |
|----------|----------|------------|
| `0`      | `00`     | `RESERVED` |
| `0`      | `01`     | `H`        |
| `0`      | `1x`     | `S`        |
| `1`      | `xx`     | `D`        |

<!-- -->

\<const\>  
<a href="" id="isa_sqrshrunb_z_zi_const__2">​</a>

Is the immediate shift amount, in the range 1 to number of bits per element, encoded in “tszh:tszl:imm3”.

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let elements : integer{} = VL DIV (2 * esize);
    let operand : bits(VL) = Z{VL}(n);
    var result : bits(VL) = Zeros{VL};
    for e = 0 to elements-1 do
        let element : bits(2*esize) = GetElem{2*esize, VL}(operand, e);
        let res : integer = (SInt(element) + 1 << (shift-1)) >> shift;
        let narrowed : bits(esize) = UnsignedSat{esize}(res);
        result = SetElem{VL, esize}(result, 2*e + 0, narrowed);
        result = SetElem{VL, esize}(result, 2*e + 1, Zeros{esize}());
    end;
    Z{VL}(d) = result;

</div>
