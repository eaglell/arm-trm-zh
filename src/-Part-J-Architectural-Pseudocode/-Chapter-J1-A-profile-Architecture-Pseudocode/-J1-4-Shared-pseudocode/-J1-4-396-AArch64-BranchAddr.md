##### ​J1.4.396 AArch64_BranchAddr

##### J1.4.396 AArch64_BranchAddr

<div>

    // AArch64_BranchAddr()
    // ====================
    // Return the virtual address with tag bits removed.
    // This is typically used when the address will be stored to the program counter.
    func AArch64_BranchAddr(vaddress : bits(64), el : bits(2)) => bits(64)
    begin
        assert !UsingAArch32();
        let msbit : integer{} = AddrTop(vaddress, TRUE, el);
        if msbit == 63 then
            return vaddress;
        elsif (el IN {EL0, EL1} || ELIsInHost(el)) && vaddress[msbit] == ‘1’ then
            return SignExtend{64}(vaddress[msbit:0]);
        else
            return ZeroExtend{64}(vaddress[msbit:0]);
        end;
    end;

</div>
