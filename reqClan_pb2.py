# -*- coding: utf-8 -*-
# Adapted for protobuf==3.10.0 compatibility
"""Generated protocol buffer code."""
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from google.protobuf import reflection as _reflection
from google.protobuf import symbol_database as _symbol_database

_sym_db = _symbol_database.Default()

DESCRIPTOR = _descriptor.FileDescriptor(
  name='reqClan.proto',
  package='',
  syntax='proto3',
  serialized_pb=b'\n\rreqClan.proto\"\x1c\n\tMyMessage\x12\x0f\n\x07\x66ield_1\x18\x01 \x01(\x03\x62\x06proto3'
)
_sym_db.RegisterFileDescriptor(DESCRIPTOR)

_MYMESSAGE = _descriptor.Descriptor(
  name='MyMessage',
  full_name='MyMessage',
  filename=None,
  file=DESCRIPTOR,
  containing_type=None,
  fields=[
    _descriptor.FieldDescriptor(
      name='field_1', full_name='MyMessage.field_1', index=0,
      number=1, type=3, cpp_type=2, label=1,
      has_default_value=False, default_value=0,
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
  serialized_start=17,
  serialized_end=45,
)

DESCRIPTOR.message_types_by_name['MyMessage'] = _MYMESSAGE

MyMessage = _reflection.GeneratedProtocolMessageType('MyMessage', (_message.Message,), {
  'DESCRIPTOR' : _MYMESSAGE,
  '__module__' : 'reqClan_pb2'
  })
_sym_db.RegisterMessage(MyMessage)
