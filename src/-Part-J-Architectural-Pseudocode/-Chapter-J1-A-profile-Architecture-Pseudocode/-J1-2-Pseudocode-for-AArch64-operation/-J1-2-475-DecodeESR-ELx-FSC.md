##### ​J1.2.475 DecodeESR_ELx_FSC

##### J1.2.475 DecodeESR_ELx_FSC

<div>

    // DecodeESR_ELx_FSC()
    // ===================
    // Decode the Fault Status Code reported by ESR_ELx.
    func DecodeESR_ELx_FSC(el : bits(2)) => Fault
    begin
        // This function decodes FSC values only for the ESR_ELx exception classes used by the
        // register conditions: Instruction Abort, Data Abort, or SError.
        let fsc : bits(6)         = ESR_EL(el)[5:0];
        let exceptype : Exception = DecodeESR_ELx_EC(el);
        assert exceptype IN {Exception_InstructionAbort, Exception_DataAbort, Exception_SError};
        if exceptype == Exception_SError then
            case fsc of
                when ‘000000’ => return Fault_Uncategorized;
                when ‘010001’ => return Fault_AsyncSError;
                otherwise     => unreachable;
            end;
        end;
        case fsc of
            when ‘0000xx’ =>
                return Fault_AddressSize;
            when ‘0001xx’, ‘101010’, ‘101011’ =>
                return Fault_Translation;
            when ‘0010xx’ =>
                return Fault_AccessFlag;
            when ‘0011xx’ =>
                return Fault_Permission;
            when ‘010000’ =>
                return Fault_SyncExternal;
            when ‘010001’ where exceptype == Exception_DataAbort =>
                return Fault_TagCheck;
            when ‘01001x’, ‘0101xx’ =>
                return Fault_SyncExternalOnWalk;
            when ‘011000’ =>
                return Fault_SyncParity;
            when ‘011001’ =>
                return Fault_AsyncParity;
            when ‘011010’, ‘011011’, ‘0111xx’ =>
                return Fault_SyncParityOnWalk;
            when ‘100001’ where exceptype == Exception_DataAbort =>
                return Fault_Alignment;
            when ‘10001x’, ‘1001xx’ =>
                return Fault_GPCFOnWalk;
            when ‘101000’ =>
                return Fault_GPCFOnOutput;
            when ‘101100’ =>
                return Fault_AddressSize;
            when ‘110000’ =>
                return Fault_TLBConflict;
            when ‘110001’ =>
                return Fault_UnsupportedAtomicHWUpdate;
            when ‘110100’ where exceptype == Exception_DataAbort =>
                return Fault_Lockdown;
            when ‘110101’ where exceptype == Exception_DataAbort =>
                return Fault_Exclusive;
            otherwise =>
                unreachable;
        end;
    end;

</div>
