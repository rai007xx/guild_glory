# -*- coding: utf-8 -*-
# Adapted for protobuf==3.10.0 compatibility
"""Generated protocol buffer code."""
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from google.protobuf import reflection as _reflection
from google.protobuf import symbol_database as _symbol_database

_sym_db = _symbol_database.Default()

DESCRIPTOR = _descriptor.FileDescriptor(
  name='StartMatch.proto',
  package='',
  syntax='proto3',
  serialized_pb=b'\n\x10StartMatch.proto\"\xec\x01\n\rStartUDPMatch\x12$\n\x04main\x18\x02 \x01(\x0b\x32\x16.StartUDPMatch.nested1\x1a\xb4\x01\n\x07nested1\x12\x33\n\x0bregion_list\x18\x07 \x03(\x0b\x32\x1e.StartUDPMatch.nested1.nested2\x12\x36\n\x0e\x63lient_version\x18\x0c \x01(\x0b\x32\x1e.StartUDPMatch.nested1.nested3\x1a\x19\n\x07nested2\x12\x0e\n\x06region\x18\x03 \x01(\t\x1a!\n\x07nested3\x12\x16\n\x0eremote_version\x18\x08 \x01(\tb\x06proto3'
)
_sym_db.RegisterFileDescriptor(DESCRIPTOR)

_STARTUDPMATCH_NESTED1_NESTED2 = _descriptor.Descriptor(
  name='nested2',
  full_name='StartUDPMatch.nested1.nested2',
  filename=None,
  file=DESCRIPTOR,
  containing_type=None,
  fields=[
    _descriptor.FieldDescriptor(
      name='region', full_name='StartUDPMatch.nested1.nested2.region', index=0,
      number=3, type=9, cpp_type=9, label=1,
      has_default_value=False, default_value=b"".decode('utf-8'),
      message_type=None, enum_type=None, containing_type=None,
      is_extension=False, extension_scope=None,
      serialized_options=None, file=DESCRIPTOR),
  ],
  nested_types=[],
  enum_types=[],
  extensions=[],
  options=None,
  is_extendable=False,
  syntax='proto3',
  extension_ranges=[],
  oneofs=[],
  serialized_start=197,
  serialized_end=222,
)

_STARTUDPMATCH_NESTED1_NESTED3 = _descriptor.Descriptor(
  name='nested3',
  full_name='StartUDPMatch.nested1.nested3',
  filename=None,
  file=DESCRIPTOR,
  containing_type=None,
  fields=[
    _descriptor.FieldDescriptor(
      name='remote_version', full_name='StartUDPMatch.nested1.nested3.remote_version', index=0,
      number=8, type=9, cpp_type=9, label=1,
      has_default_value=False, default_value=b"".decode('utf-8'),
      message_type=None, enum_type=None, containing_type=None,
      is_extension=False, extension_scope=None,
      serialized_options=None, file=DESCRIPTOR),
  ],
  nested_types=[],
  enum_types=[],
  extensions=[],
  options=None,
  is_extendable=False,
  syntax='proto3',
  extension_ranges=[],
  oneofs=[],
  serialized_start=224,
  serialized_end=257,
)

_STARTUDPMATCH_NESTED1 = _descriptor.Descriptor(
  name='nested1',
  full_name='StartUDPMatch.nested1',
  filename=None,
  file=DESCRIPTOR,
  containing_type=None,
  fields=[
    _descriptor.FieldDescriptor(
      name='region_list', full_name='StartUDPMatch.nested1.region_list', index=0,
      number=7, type=11, cpp_type=10, label=3,
      has_default_value=False, default_value=[],
      message_type=None, enum_type=None, containing_type=None,
      is_extension=False, extension_scope=None,
      serialized_options=None, file=DESCRIPTOR),
    _descriptor.FieldDescriptor(
      name='client_version', full_name='StartUDPMatch.nested1.client_version', index=1,
      number=12, type=11, cpp_type=10, label=1,
      has_default_value=False, default_value=None,
      message_type=None, enum_type=None, containing_type=None,
      is_extension=False, extension_scope=None,
      serialized_options=None, file=DESCRIPTOR),
  ],
  nested_types=[_STARTUDPMATCH_NESTED1_NESTED2, _STARTUDPMATCH_NESTED1_NESTED3],
  enum_types=[],
  extensions=[],
  options=None,
  is_extendable=False,
  syntax='proto3',
  extension_ranges=[],
  oneofs=[],
  serialized_start=77,
  serialized_end=257,
)

_STARTUDPMATCH = _descriptor.Descriptor(
  name='StartUDPMatch',
  full_name='StartUDPMatch',
  filename=None,
  file=DESCRIPTOR,
  containing_type=None,
  fields=[
    _descriptor.FieldDescriptor(
      name='main', full_name='StartUDPMatch.main', index=0,
      number=2, type=11, cpp_type=10, label=1,
      has_default_value=False, default_value=None,
      message_type=None, enum_type=None, containing_type=None,
      is_extension=False, extension_scope=None,
      serialized_options=None, file=DESCRIPTOR),
  ],
  nested_types=[_STARTUDPMATCH_NESTED1],
  enum_types=[],
  extensions=[],
  options=None,
  is_extendable=False,
  syntax='proto3',
  extension_ranges=[],
  oneofs=[],
  serialized_start=21,
  serialized_end=257,
)

_STARTUDPMATCH_NESTED1.fields_by_name['region_list'].message_type = _STARTUDPMATCH_NESTED1_NESTED2
_STARTUDPMATCH_NESTED1.fields_by_name['client_version'].message_type = _STARTUDPMATCH_NESTED1_NESTED3
_STARTUDPMATCH_NESTED1_NESTED2.containing_type = _STARTUDPMATCH_NESTED1
_STARTUDPMATCH_NESTED1_NESTED3.containing_type = _STARTUDPMATCH_NESTED1
_STARTUDPMATCH_NESTED1.containing_type = _STARTUDPMATCH
_STARTUDPMATCH.fields_by_name['main'].message_type = _STARTUDPMATCH_NESTED1
DESCRIPTOR.message_types_by_name['StartUDPMatch'] = _STARTUDPMATCH

StartUDPMatch = _reflection.GeneratedProtocolMessageType('StartUDPMatch', (_message.Message,), {
  'nested1' : _reflection.GeneratedProtocolMessageType('nested1', (_message.Message,), {
    'nested2' : _reflection.GeneratedProtocolMessageType('nested2', (_message.Message,), {
      'DESCRIPTOR' : _STARTUDPMATCH_NESTED1_NESTED2,
      '__module__' : 'StartMatch_pb2'
      }),
    'nested3' : _reflection.GeneratedProtocolMessageType('nested3', (_message.Message,), {
      'DESCRIPTOR' : _STARTUDPMATCH_NESTED1_NESTED3,
      '__module__' : 'StartMatch_pb2'
      }),
    'DESCRIPTOR' : _STARTUDPMATCH_NESTED1,
    '__module__' : 'StartMatch_pb2'
    }),
  'DESCRIPTOR' : _STARTUDPMATCH,
  '__module__' : 'StartMatch_pb2'
  })
_sym_db.RegisterMessage(StartUDPMatch)
_sym_db.RegisterMessage(StartUDPMatch.nested1)
_sym_db.RegisterMessage(StartUDPMatch.nested1.nested2)
_sym_db.RegisterMessage(StartUDPMatch.nested1.nested3)
