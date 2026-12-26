##### ​J1.3.98 AArch32_MemSingle

##### J1.3.98 AArch32_MemSingle

<div>

    // AArch32_MemSingle
    // =================
    accessor AArch32_MemSingle{size : integer{8, 16, 32, 64}}(address : bits(32),
                                                              accdesc : AccessDescriptor,
                                                              aligned : boolean) <=> value : bits(size)
    begin
        // Perform an atomic, little-endian read of ‘size’ bits.
        getter
            let bytes : integer{} = size DIV 8;
            var value : bits(size);
            var memaddrdesc : AddressDescriptor;
            var memstatus : PhysMemRetStatus;
            (value, memaddrdesc, memstatus) = AArch32_MemSingleRead{size}(address, accdesc, aligned);
            // Check for a fault from translation or the output of translation.
            if IsFault(memaddrdesc) then
                AArch32_Abort(memaddrdesc.fault);
            end;
            // Check for external aborts.
            if IsFault(memstatus) then
                HandleExternalAbort(memstatus, accdesc.write, memaddrdesc, bytes, accdesc);
            end;
            return value;
        end;
        // Perform an atomic, little-endian write of ‘size’ bits.
        setter
            let bytes : integer{} = size DIV 8;
            var memaddrdesc : AddressDescriptor;
            var memstatus : PhysMemRetStatus;
            (memaddrdesc, memstatus) = AArch32_MemSingleWrite{size}(address, accdesc, aligned, value);
            // Check for a fault from translation or the output of translation.
            if IsFault(memaddrdesc) then
                AArch32_Abort(memaddrdesc.fault);
            end;
            // Check for external aborts.
            if IsFault(memstatus) then
                HandleExternalWriteAbort(memstatus, memaddrdesc, bytes, accdesc);
            end;
            return;
        end;
    end;

</div>
