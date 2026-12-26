##### ​C8.2.280
FTMAD

##### C8.2.280 FTMAD

Floating-point trigonometric multiply-add coefficient

This instruction multiplies each element of the first source vector by the absolute value of the corresponding element of the second source vector and performs a fused addition of each product with a value obtained from a table of hard-wired coefficients, and destructively places the results in the first source vector. This instruction is unpredicated.

The coefficients are selected by a combination of the sign bit in the second source element and an immediate index in the range 0 to 7.

`FTMAD` can be combined with `FTSMUL` and `FTSSEL` to calculate values for sin(x) and cos(x). For more information, see `FTSMUL`. The coefficients are intended to provide accurate results for `FTSMUL` inputs in the range -π/4 \< x ≤ π/4.

For double-precision operations, the coefficients are:

| element2\<63\> | Index | Hexadecimal          | Approximate value |
|----------------|-------|----------------------|-------------------|
| 0              | 0     | `0x3FF0000000000000` | 1                 |
| 0              | 1     | `0xBFC5555555555543` | -1/3!             |
| 0              | 2     | `0x3F8111111110F30C` | 1/5!              |
| 0              | 3     | `0xBF2A01A019B92FC6` | -1/7!             |
| 0              | 4     | `0x3EC71DE351F3D22B` | 1/9!              |
| 0              | 5     | `0xBE5AE5E2B60F7B91` | -1/11!            |
| 0              | 6     | `0x3DE5D8408868552F` | 1/13!             |
| 0              | 7     | `0x0000000000000000` | 0                 |
| 1              | 0     | `0x3FF0000000000000` | 1                 |
| 1              | 1     | `0xBFE0000000000000` | -1/2!             |
| 1              | 2     | `0x3FA5555555555536` | 1/4!              |
| 1              | 3     | `0xBF56C16C16C13A0B` | -1/6!             |
| 1              | 4     | `0x3EFA01A019B1E8D8` | 1/8!              |
| 1              | 5     | `0xBE927E4F7282F468` | -1/10!            |
| 1              | 6     | `0x3E21EE96D2641B13` | 1/12!             |
| 1              | 7     | `0xBDA8F76380FBB401` | -1/14!            |

For single-precision operations, the coefficients are:

| element2\<63\> | Index | Hexadecimal  | Approximate value |
|----------------|-------|--------------|-------------------|
| 0              | 0     | `0x3F800000` | 1                 |
| 0              | 1     | `0xBE2AAAAB` | -1/3!             |
| 0              | 2     | `0x3C088886` | 1/5!              |
| 0              | 3     | `0xB95008B9` | -1/7!             |
| 0              | 4     | `0x36369D6D` | 1/9!              |
| 0              | 5     | `0x00000000` | 0                 |
| 0              | 6     | `0x00000000` | 0                 |
| 0              | 7     | `0x00000000` | 0                 |
| 1              | 0     | `0x3F800000` | 1                 |
| 1              | 1     | `0xBF000000` | -1/2!             |
| 1              | 2     | `0x3D2AAAA6` | 1/4!              |
| 1              | 3     | `0xBAB60705` | -1/6!             |
| 1              | 4     | `0x37CD37CC` | 1/8!              |
| 1              | 5     | `0x00000000` | 0                 |
| 1              | 6     | `0x00000000` | 0                 |
| 1              | 7     | `0x00000000` | 0                 |

For half-precision operations, the coefficients are:

| element2\<63\> | Index | Hexadecimal | Approximate value |
|----------------|-------|-------------|-------------------|
| 0              | 0     | `0x3C00`    | 1                 |
| 0              | 1     | `0xB155`    | -1/3!             |
| 0              | 2     | `0x2030`    | 1/5!              |
| 0              | 3     | `0x0000`    | 0                 |
| 0              | 4     | `0x0000`    | 0                 |
| 0              | 5     | `0x0000`    | 0                 |
| 0              | 6     | `0x0000`    | 0                 |
| 0              | 7     | `0x0000`    | 0                 |
| 1              | 0     | `0x3C00`    | 1                 |
| 1              | 1     | `0xB800`    | -1/2!             |
| 1              | 2     | `0x293A`    | 1/4!              |
| 1              | 3     | `0x0000`    | 0                 |
| 1              | 4     | `0x0000`    | 0                 |
| 1              | 5     | `0x0000`    | 0                 |
| 1              | 6     | `0x0000`    | 0                 |
| 1              | 7     | `0x0000`    | 0                 |

This instruction is illegal when executed in Streaming SVE mode, unless FEAT_SME_FA64 is implemented and enabled.

###### SVE

###### (FEAT_SVE)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a092?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a092" />

</div>

###### Encoding

<div>

    FTMAD  <Zdn>.<T>, <Zdn>.<T>, <Zm>.<T>, #<imm>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) then EndOfDecode(Decode_UNDEF); end;
    if size == ‘00’ then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 8 << UInt(size);
    let dn : integer = UInt(Zdn);
    let m : integer = UInt(Zm);
    let imm : integer = UInt(imm3);

</div>

###### Assembler Symbols

\<Zdn\>  
<a href="" id="isa_ftmad_z_zzi_zdn">​</a>

Is the name of the first source and destination scalable vector register, encoded in the “Zdn” field.

<!-- -->

\<T\>  
<a href="" id="isa_ftmad_z_zzi_t__53">​</a>

Is the size specifier, encoded in “size”:

| **size** | **\<T\>**  |
|----------|------------|
| `00`     | `RESERVED` |
| `01`     | `H`        |
| `10`     | `S`        |
| `11`     | `D`        |

<!-- -->

\<Zm\>  
<a href="" id="isa_ftmad_z_zzi_zm">​</a>

Is the name of the second source scalable vector register, encoded in the “Zm” field.

<!-- -->

\<imm\>  
<a href="" id="isa_ftmad_z_zzi_imm__57">​</a>

Is the unsigned immediate operand, in the range 0 to 7, encoded in the “imm3” field.

###### Operation

<div>

    CheckNonStreamingSVEEnabled();
    let VL : integer{} = CurrentVL();
    let elements : integer{} = VL DIV esize;
    let operand1 : bits(VL) = Z{VL}(dn);
    let operand2 : bits(VL) = Z{VL}(m);
    var result : bits(VL);
    for e = 0 to elements-1 do
        let element1 : bits(esize) = GetElem{esize, VL}(operand1, e);
        let element2 : bits(esize) = GetElem{esize, VL}(operand2, e);
        let sum : bits(esize) = FPTrigMAdd{esize}(imm, element1, element2, FPCR());
        result = SetElem{VL, esize}(result, e, sum);
    end;
    Z{VL}(dn) = result;

</div>

###### Operational Information

This instruction might be immediately preceded in program order by a `MOVPRFX` instruction. The `MOVPRFX` must conform to all of the following requirements, otherwise the behavior of the `MOVPRFX` and this instruction is <span class="small">CONSTRAINED UNPREDICTABLE</span>:

- The `MOVPRFX` must be unpredicated.
- The `MOVPRFX` must specify the same destination register as this instruction.
- The destination register must not refer to architectural register state referenced by any other source operand register of this instruction.
