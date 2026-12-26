##### ​C6.2.317 PRFM
(immediate)

##### C6.2.317 PRFM (immediate)

Prefetch memory (immediate)

This instruction provides a hint to the memory system.

The `PRFM IR` variant of this instruction signals to the memory system that the thread of execution on the current PE will read a location that might not yet have been updated with the value the thread needs, and that the memory system should optimize for low-latency delivery of that value when the write by the other observer does occur.

The other variants of this instruction signal to the memory system that memory accesses to a location are likely to occur soon. The memory system can respond by taking actions that are expected to speed up the memory access when it does occur, such as making the cache line containing the specified address available at the level of cache specified by the instruction.

For all variants of this instruction, the address for memory accesses is calculated from a base register value and an immediate offset.

The `<prfop>` operand specifies the prefetch hint as follows:

- Access type:
  - When FEAT_PCDPHINT is implemented, IR for intent to read on update.
  - PLD for prefetch for load.
  - PLI for prefetch for execute.
  - PST for prefetch for store.
- Target cache level:
  - L1 for Level 1 cache.
  - L2 for Level 2 cache.
  - L3 for Level 3 cache.
  - When FEAT_PRFMSLC is implemented, SLC for system level cache.
- Policy:
  - KEEP for retained or temporal prefetch, allocated in the cache normally.
  - STRM for streaming or non-temporal prefetch, for data that is used only once.

The effect of a `PRFM` instruction is <span class="small">IMPLEMENTATION DEFINED</span>. For more information, see <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-2-Loads-and-stores/-C3-2-16-Prefetch-memory?lang=en#cegggide" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C3-A64-Instruction-Set-Overview/-C3-2-Loads-and-stores/-C3-2-16-Prefetch-memory?lang=en#cegggide">Prefetch memory</a>.

For information about addressing modes, see <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C1-The-A64-Instruction-Set/-C1-3-Address-generation/-C1-3-3-Load-store-addressing-modes?lang=en#chdiiibb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C1-The-A64-Instruction-Set/-C1-3-Address-generation/-C1-3-3-Load-store-addressing-modes?lang=en#chdiiibb">Load/Store addressing modes</a>.

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a633?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a633" />

</div>

###### Encoding

<div>

    PRFM  (<prfop>|#<imm5>), [<Xn|SP>{, #<pimm>}]

</div>

###### Decode for this encoding

<div>

    let offset : bits(64) = LSL(ZeroExtend{64}(imm12), 3);
    let n : integer = UInt(Rn);
    let t : integer = UInt(Rt);
    let nontemporal : boolean = FALSE;
    let tagchecked : boolean = FALSE;

</div>

###### Assembler Symbols

\<prfop\>  
<a href="" id="isa_prfm_imm_rt_prfop__3">​</a>

Is the prefetch operation, encoded in “Rt”:

| **Rt**  | **\<prfop\>** | **Architectural Feature** |
|---------|---------------|---------------------------|
| `00000` | `PLDL1KEEP`   | `-`                       |
| `00001` | `PLDL1STRM`   | `-`                       |
| `00010` | `PLDL2KEEP`   | `-`                       |
| `00011` | `PLDL2STRM`   | `-`                       |
| `00100` | `PLDL3KEEP`   | `-`                       |
| `00101` | `PLDL3STRM`   | `-`                       |
| `00110` | `PLDSLCKEEP`  | `FEAT_PRFMSLC`            |
| `00111` | `PLDSLCSTRM`  | `FEAT_PRFMSLC`            |
| `01000` | `PLIL1KEEP`   | `-`                       |
| `01001` | `PLIL1STRM`   | `-`                       |
| `01010` | `PLIL2KEEP`   | `-`                       |
| `01011` | `PLIL2STRM`   | `-`                       |
| `01100` | `PLIL3KEEP`   | `-`                       |
| `01101` | `PLIL3STRM`   | `-`                       |
| `01110` | `PLISLCKEEP`  | `FEAT_PRFMSLC`            |
| `01111` | `PLISLCSTRM`  | `FEAT_PRFMSLC`            |
| `10000` | `PSTL1KEEP`   | `-`                       |
| `10001` | `PSTL1STRM`   | `-`                       |
| `10010` | `PSTL2KEEP`   | `-`                       |
| `10011` | `PSTL2STRM`   | `-`                       |
| `10100` | `PSTL3KEEP`   | `-`                       |
| `10101` | `PSTL3STRM`   | `-`                       |
| `10110` | `PSTSLCKEEP`  | `FEAT_PRFMSLC`            |
| `10111` | `PSTSLCSTRM`  | `FEAT_PRFMSLC`            |
| `11000` | `IR`          | `FEAT_PCDPHINT`           |

For other encodings of the “Rt” field, use \<imm5\>.

<!-- -->

\<imm5\>  
<a href="" id="isa_prfm_imm_rt_imm5">​</a>

Is the prefetch operation encoding as an immediate, in the range 0 to 31, encoded in the “Rt” field.

This syntax is only for encodings that are not accessible using `<prfop>`.

<!-- -->

\<Xn\|SP\>  
<a href="" id="isa_prfm_imm_xnsp_option">​</a>

Is the 64-bit name of the general-purpose base register or stack pointer, encoded in the “Rn” field.

<!-- -->

\<pimm\>  
<a href="" id="isa_prfm_imm_pimm__8">​</a>

Is the optional positive immediate byte offset, a multiple of 8 in the range 0 to 32760, defaulting to 0 and encoded in the “imm12” field as \<pimm\>/8.

###### Operation

<div>

    var address : bits(64);
    let privileged : boolean = PSTATE.EL != EL0;
    let accdesc : AccessDescriptor = CreateAccDescGPR(MemOp_PREFETCH, nontemporal, privileged,
                                                      tagchecked, t);
    if n == 31 then
        address = SP{64}();
    else
        address = X{64}(n);
    end;
    address = AddressAdd(address, offset, accdesc);
    let supports_ir : boolean = IsFeatureImplemented(FEAT_PCDPHINT);
    Prefetch(address, t[4:0], supports_ir);

</div>
