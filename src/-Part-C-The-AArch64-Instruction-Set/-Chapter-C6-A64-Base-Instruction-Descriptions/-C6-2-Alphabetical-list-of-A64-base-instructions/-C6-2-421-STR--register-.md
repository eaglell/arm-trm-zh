##### ​C6.2.421 STR
(register)

##### C6.2.421 STR (register)

Store register (register)

This instruction calculates an address from a base register value and an offset register value, and stores a 32-bit word or a 64-bit doubleword to the calculated address, from a register. For information about addressing modes, see <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C1-The-A64-Instruction-Set/-C1-3-Address-generation/-C1-3-3-Load-store-addressing-modes?lang=en#chdiiibb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C1-The-A64-Instruction-Set/-C1-3-Address-generation/-C1-3-3-Load-store-addressing-modes?lang=en#chdiiibb">Load/Store addressing modes</a>.

The instruction uses an offset addressing mode, that calculates the address used for the memory access from a base register value and an offset register value. The offset can be optionally shifted and extended.

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a59a?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a59a" />

</div>

###### Encoding for the 32-bit variant

Applies when `(size == '10')`

<div>

    STR  <Wt>, [<Xn|SP>, (<Wm>|<Xm>){, <extend> {<amount>}}]

</div>

###### Encoding for the 64-bit variant

Applies when `(size == '11')`

<div>

    STR  <Xt>, [<Xn|SP>, (<Wm>|<Xm>){, <extend> {<amount>}}]

</div>

###### Decode for all variants of this encoding

<div>

    if option[1] == ‘0’ then EndOfDecode(Decode_UNDEF); end;         // sub-word index
    let extend_type : ExtendType = DecodeRegExtend(option);
    let scale : integer{} = UInt(size);
    let shift : integer{} = if S == ‘1’ then scale else 0;

</div>

###### Assembler Symbols

\<Wt\>  
<a href="" id="isa_str_reg_gen_wtorwzr__4">​</a>

Is the 32-bit name of the general-purpose register to be transferred, encoded in the “Rt” field.

<!-- -->

\<Xn\|SP\>  
<a href="" id="isa_str_reg_gen_xnsp_option">​</a>

Is the 64-bit name of the general-purpose base register or stack pointer, encoded in the “Rn” field.

<!-- -->

\<Wm\>  
<a href="" id="isa_str_reg_gen_wmorwzr">​</a>

When `option<0>` is set to 0, is the 32-bit name of the general-purpose index register, encoded in the “Rm” field.

<!-- -->

\<Xm\>  
<a href="" id="isa_str_reg_gen_xmorxzr__2">​</a>

When `option<0>` is set to 1, is the 64-bit name of the general-purpose index register, encoded in the “Rm” field.

<!-- -->

\<extend\>  
<a href="" id="isa_str_reg_gen_extend_option__3">​</a>

Is the index extend/shift specifier, defaulting to LSL, and which must be omitted for the LSL option when \<amount\> is omitted, encoded in “option”:

| **option** | **\<extend\>** |
|------------|----------------|
| `010`      | `UXTW`         |
| `011`      | `LSL`          |
| `110`      | `SXTW`         |
| `111`      | `SXTX`         |

<!-- -->

\<amount\>  
<a href="" id="isa_str_reg_gen_amount_option__4">​</a>

For the “32-bit” variant: is the index shift amount, optional only when \<extend\> is not LSL. Where it is permitted to be optional, it defaults to \#0. It is encoded in “S”:

| **S** | **\<amount\>** |
|-------|----------------|
| `0`   | `#0`           |
| `1`   | `#2`           |

<a href="" id="isa_str_reg_gen_amount_option__6">​</a>

For the “64-bit” variant: is the index shift amount, optional only when \<extend\> is not LSL. Where it is permitted to be optional, it defaults to \#0. It is encoded in “S”:

| **S** | **\<amount\>** |
|-------|----------------|
| `0`   | `#0`           |
| `1`   | `#3`           |

<!-- -->

\<Xt\>  
<a href="" id="isa_str_reg_gen_xtorxzr__11">​</a>

Is the 64-bit name of the general-purpose register to be transferred, encoded in the “Rt” field.

###### Shared Decode

<div>

    let t : integer{} = UInt(Rt);
    let n : integer{} = UInt(Rn);
    let m : integer{} = UInt(Rm);
    let datasize : integer{} = 8 << scale;
    let nontemporal : boolean = FALSE;
    let tagchecked : boolean = TRUE;

</div>

###### Operation

<div>

    let offset : bits(64) = ExtendReg{64}(m, extend_type, shift);
    var address : bits(64);
    let privileged : boolean = PSTATE.EL != EL0;
    let accdesc : AccessDescriptor = CreateAccDescGPR(MemOp_STORE, nontemporal, privileged,
                                                      tagchecked, t);
    if n == 31 then
        CheckSPAlignment();
        address = SP{64}();
    else
        address = X{64}(n);
    end;
    address = AddressAdd(address, offset, accdesc);
    Mem{datasize}(address, accdesc) = X{datasize}(t);

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
