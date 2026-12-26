##### ​J1.2.303 AArch64_LogicalAddressTag

##### J1.2.303 AArch64_LogicalAddressTag

<div>

    // AArch64_LogicalAddressTag()
    // ===========================
    // Extract the Logical Address Tag from an address
    func AArch64_LogicalAddressTag(vaddr : bits(64)) => bits(4)
    begin
        return vaddr[59:56];
    end;

</div>
