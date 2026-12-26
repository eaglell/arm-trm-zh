##### ​J1.2.307 AArch64_MemTag

##### J1.2.307 AArch64_MemTag

<div>

    // AArch64_MemTag - accessor
    // =========================
    accessor AArch64_MemTag(address : bits(64), accdesc : AccessDescriptor) <=> value : bits(4)
    begin
        // Load an Allocation Tag from memory.
        getter
            var value : bits(4);
            var memaddrdesc : AddressDescriptor;
            var memstatus : PhysMemRetStatus;
            (value, memaddrdesc, memstatus) = AArch64_MemTagRead(address, accdesc);
            if IsFault(memaddrdesc) then
                AArch64_Abort(memaddrdesc.fault);
            end;
            if IsFault(memstatus) then
                HandleExternalReadAbort(memstatus, memaddrdesc, 1, accdesc);
            end;
            return value;
        end;
        // Store an Allocation Tag to memory.
        setter
            var memaddrdesc : AddressDescriptor;
            var memstatus : PhysMemRetStatus;
            (memaddrdesc, memstatus) = AArch64_MemTagWrite(address, accdesc, value);
            if IsFault(memaddrdesc) then
                AArch64_Abort(memaddrdesc.fault);
            end;
            if IsFault(memstatus) then
                HandleExternalWriteAbort(memstatus, memaddrdesc, 1, accdesc);
            end;
        end;
    end;

</div>
