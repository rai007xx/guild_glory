# -*- coding: utf-8 -*-
# Adapted for protobuf==3.10.0 compatibility
"""Generated protocol buffer code."""
from google.protobuf import descriptor as _descriptor
from google.protobuf import descriptor_pb2 as _descriptor_pb2
from google.protobuf import descriptor_pool as _descriptor_pool
from google.protobuf import message as _message
from google.protobuf import reflection as _reflection
from google.protobuf import symbol_database as _symbol_database

_sym_db = _symbol_database.Default()

_FD = _descriptor_pb2.FieldDescriptorProto

def _field(name, number, ftype, label=_FD.LABEL_OPTIONAL, type_name=None):
  kwargs = {
      'name': name,
      'number': number,
      'type': ftype,
      'label': label,
  }
  if type_name is not None:
    kwargs['type_name'] = type_name
  return _FD(**kwargs)

_fdp = _descriptor_pb2.FileDescriptorProto(
    name='thunderFF.proto',
    package='',
    syntax='proto3',
    message_type=[
        _descriptor_pb2.DescriptorProto(
            name='MajorLoginReq',
            field=[
                _field('event_time', 3, _FD.TYPE_STRING),
                _field('game_name', 4, _FD.TYPE_STRING),
                _field('platform_id', 5, _FD.TYPE_INT32),
                _field('client_version', 7, _FD.TYPE_STRING),
                _field('system_software', 8, _FD.TYPE_STRING),
                _field('system_hardware', 9, _FD.TYPE_STRING),
                _field('telecom_operator', 10, _FD.TYPE_STRING),
                _field('network_type', 11, _FD.TYPE_STRING),
                _field('screen_width', 12, _FD.TYPE_UINT32),
                _field('screen_height', 13, _FD.TYPE_UINT32),
                _field('screen_dpi', 14, _FD.TYPE_STRING),
                _field('processor_details', 15, _FD.TYPE_STRING),
                _field('memory', 16, _FD.TYPE_UINT32),
                _field('gpu_renderer', 17, _FD.TYPE_STRING),
                _field('gpu_version', 18, _FD.TYPE_STRING),
                _field('unique_device_id', 19, _FD.TYPE_STRING),
                _field('client_ip', 20, _FD.TYPE_STRING),
                _field('language', 21, _FD.TYPE_STRING),
                _field('open_id', 22, _FD.TYPE_STRING),
                _field('open_id_type', 23, _FD.TYPE_STRING),
                _field('device_type', 24, _FD.TYPE_STRING),
                _field('memory_available', 25, _FD.TYPE_MESSAGE, type_name='.MajorLoginGameSecurity'),
                _field('access_token', 29, _FD.TYPE_STRING),
                _field('platform_sdk_id', 30, _FD.TYPE_INT32),
                _field('network_operator_a', 41, _FD.TYPE_STRING),
                _field('network_type_a', 42, _FD.TYPE_STRING),
                _field('client_using_version', 57, _FD.TYPE_STRING),
                _field('external_storage_total', 60, _FD.TYPE_INT32),
                _field('external_storage_available', 61, _FD.TYPE_INT32),
                _field('internal_storage_total', 62, _FD.TYPE_INT32),
                _field('internal_storage_available', 63, _FD.TYPE_INT32),
                _field('game_disk_storage_available', 64, _FD.TYPE_INT32),
                _field('game_disk_storage_total', 65, _FD.TYPE_INT32),
                _field('external_sdcard_avail_storage', 66, _FD.TYPE_INT32),
                _field('external_sdcard_total_storage', 67, _FD.TYPE_INT32),
                _field('login_by', 73, _FD.TYPE_INT32),
                _field('library_path', 74, _FD.TYPE_STRING),
                _field('reg_avatar', 76, _FD.TYPE_INT32),
                _field('library_token', 77, _FD.TYPE_STRING),
                _field('channel_type', 78, _FD.TYPE_INT32),
                _field('cpu_type', 79, _FD.TYPE_INT32),
                _field('cpu_architecture', 81, _FD.TYPE_STRING),
                _field('client_version_code', 83, _FD.TYPE_STRING),
                _field('graphics_api', 86, _FD.TYPE_STRING),
                _field('supported_astc_bitset', 87, _FD.TYPE_UINT32),
                _field('login_open_id_type', 88, _FD.TYPE_INT32),
                _field('analytics_detail', 89, _FD.TYPE_BYTES),
                _field('loading_time', 92, _FD.TYPE_UINT32),
                _field('release_channel', 93, _FD.TYPE_STRING),
                _field('extra_info', 94, _FD.TYPE_STRING),
                _field('android_engine_init_flag', 95, _FD.TYPE_UINT32),
                _field('if_push', 97, _FD.TYPE_INT32),
                _field('is_vpn', 98, _FD.TYPE_INT32),
                _field('origin_platform_type', 99, _FD.TYPE_STRING),
                _field('primary_platform_type', 100, _FD.TYPE_STRING),
            ],
        ),
        _descriptor_pb2.DescriptorProto(
            name='MajorLoginGameSecurity',
            field=[
                _field('version', 6, _FD.TYPE_INT32),
                _field('hidden_value', 8, _FD.TYPE_UINT64),
            ],
        ),
        _descriptor_pb2.DescriptorProto(
            name='MajorLoginRes',
            field=[
                _field('account_id', 1, _FD.TYPE_UINT64),
                _field('region', 2, _FD.TYPE_STRING),
                _field('token', 8, _FD.TYPE_STRING),
                _field('url', 10, _FD.TYPE_STRING),
                _field('server_time', 21, _FD.TYPE_UINT64),
                _field('aes_ak', 22, _FD.TYPE_BYTES),
                _field('iv_i', 23, _FD.TYPE_BYTES),
            ],
        ),
        _descriptor_pb2.DescriptorProto(
            name='GetLoginDataRes',
            field=[
                _field('nickname', 4, _FD.TYPE_STRING),
                _field('functional_addrs', 14, _FD.TYPE_STRING),
                _field('informational_addrs', 32, _FD.TYPE_STRING),
            ],
        ),
        _descriptor_pb2.DescriptorProto(
            name='StartMatch',
            field=[
                _field('main', 2, _FD.TYPE_MESSAGE, type_name='.StartMatch.nested1'),
            ],
            nested_type=[
                _descriptor_pb2.DescriptorProto(
                    name='nested1',
                    field=[
                        _field(
                            'region_list',
                            7,
                            _FD.TYPE_MESSAGE,
                            label=_FD.LABEL_REPEATED,
                            type_name='.StartMatch.nested1.nested2',
                        ),
                        _field(
                            'client_version',
                            12,
                            _FD.TYPE_MESSAGE,
                            type_name='.StartMatch.nested1.nested3',
                        ),
                    ],
                    nested_type=[
                        _descriptor_pb2.DescriptorProto(
                            name='nested2',
                            field=[
                                _field('region', 3, _FD.TYPE_STRING),
                            ],
                        ),
                        _descriptor_pb2.DescriptorProto(
                            name='nested3',
                            field=[
                                _field('remote_version', 8, _FD.TYPE_STRING),
                            ],
                        ),
                    ],
                ),
            ],
        ),
    ],
)

_serialized_pb = _fdp.SerializeToString()
_descriptor_pool.Default().AddSerializedFile(_serialized_pb)
DESCRIPTOR = _descriptor.FileDescriptor(
    name='thunderFF.proto',
    package='',
    syntax='proto3',
    serialized_pb=_serialized_pb,
)
_sym_db.RegisterFileDescriptor(DESCRIPTOR)

_MAJORLOGINREQ = DESCRIPTOR.message_types_by_name['MajorLoginReq']
_MAJORLOGINGAMESECURITY = DESCRIPTOR.message_types_by_name['MajorLoginGameSecurity']
_MAJORLOGINRES = DESCRIPTOR.message_types_by_name['MajorLoginRes']
_GETLOGINDATARES = DESCRIPTOR.message_types_by_name['GetLoginDataRes']
_STARTMATCH = DESCRIPTOR.message_types_by_name['StartMatch']
_STARTMATCH_NESTED1 = _STARTMATCH.nested_types_by_name['nested1']
_STARTMATCH_NESTED1_NESTED2 = _STARTMATCH_NESTED1.nested_types_by_name['nested2']
_STARTMATCH_NESTED1_NESTED3 = _STARTMATCH_NESTED1.nested_types_by_name['nested3']

MajorLoginReq = _reflection.GeneratedProtocolMessageType('MajorLoginReq', (_message.Message,), {
    'DESCRIPTOR': _MAJORLOGINREQ,
    '__module__': 'JXEFF_pb2',
})
_sym_db.RegisterMessage(MajorLoginReq)

MajorLoginGameSecurity = _reflection.GeneratedProtocolMessageType('MajorLoginGameSecurity', (_message.Message,), {
    'DESCRIPTOR': _MAJORLOGINGAMESECURITY,
    '__module__': 'JXEFF_pb2',
})
_sym_db.RegisterMessage(MajorLoginGameSecurity)

MajorLoginRes = _reflection.GeneratedProtocolMessageType('MajorLoginRes', (_message.Message,), {
    'DESCRIPTOR': _MAJORLOGINRES,
    '__module__': 'JXEFF_pb2',
})
_sym_db.RegisterMessage(MajorLoginRes)

GetLoginDataRes = _reflection.GeneratedProtocolMessageType('GetLoginDataRes', (_message.Message,), {
    'DESCRIPTOR': _GETLOGINDATARES,
    '__module__': 'JXEFF_pb2',
})
_sym_db.RegisterMessage(GetLoginDataRes)

StartMatch = _reflection.GeneratedProtocolMessageType('StartMatch', (_message.Message,), {
    'nested1': _reflection.GeneratedProtocolMessageType('nested1', (_message.Message,), {
        'nested2': _reflection.GeneratedProtocolMessageType('nested2', (_message.Message,), {
            'DESCRIPTOR': _STARTMATCH_NESTED1_NESTED2,
            '__module__': 'JXEFF_pb2',
        }),
        'nested3': _reflection.GeneratedProtocolMessageType('nested3', (_message.Message,), {
            'DESCRIPTOR': _STARTMATCH_NESTED1_NESTED3,
            '__module__': 'JXEFF_pb2',
        }),
        'DESCRIPTOR': _STARTMATCH_NESTED1,
        '__module__': 'JXEFF_pb2',
    }),
    'DESCRIPTOR': _STARTMATCH,
    '__module__': 'JXEFF_pb2',
})
_sym_db.RegisterMessage(StartMatch)
_sym_db.RegisterMessage(StartMatch.nested1)
_sym_db.RegisterMessage(StartMatch.nested1.nested2)
_sym_db.RegisterMessage(StartMatch.nested1.nested3)
