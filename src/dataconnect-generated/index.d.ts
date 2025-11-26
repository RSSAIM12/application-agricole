import { ConnectorConfig, DataConnect, QueryRef, QueryPromise, MutationRef, MutationPromise } from 'firebase/data-connect';

export const connectorConfig: ConnectorConfig;

export type TimestampString = string;
export type UUIDString = string;
export type Int64String = string;
export type DateString = string;




export interface AddNewEquipmentData {
  equipment_insert: Equipment_Key;
}

export interface AddNewEquipmentVariables {
  userId: UUIDString;
  name: string;
  purchaseDate: DateString;
  type: string;
}

export interface CropInstance_Key {
  id: UUIDString;
  __typename?: 'CropInstance_Key';
}

export interface CropType_Key {
  id: UUIDString;
  __typename?: 'CropType_Key';
}

export interface Equipment_Key {
  id: UUIDString;
  __typename?: 'Equipment_Key';
}

export interface Field_Key {
  id: UUIDString;
  __typename?: 'Field_Key';
}

export interface GetCropInstancesForFieldData {
  cropInstances: ({
    id: UUIDString;
    cropType: {
      name: string;
    };
      plantingDate: DateString;
      expectedHarvestDate: DateString;
      actualHarvestDate?: DateString | null;
      yieldQuantity?: number | null;
      yieldUnit?: string | null;
  } & CropInstance_Key)[];
}

export interface GetCropInstancesForFieldVariables {
  fieldId: UUIDString;
}

export interface ListFieldsData {
  fields: ({
    id: UUIDString;
    name: string;
    locationDescription: string;
    sizeAcres: number;
    soilType?: string | null;
  } & Field_Key)[];
}

export interface Task_Key {
  id: UUIDString;
  __typename?: 'Task_Key';
}

export interface UpdateTaskStatusData {
  task_update?: Task_Key | null;
}

export interface UpdateTaskStatusVariables {
  id: UUIDString;
  status: string;
}

export interface User_Key {
  id: UUIDString;
  __typename?: 'User_Key';
}

interface AddNewEquipmentRef {
  /* Allow users to create refs without passing in DataConnect */
  (vars: AddNewEquipmentVariables): MutationRef<AddNewEquipmentData, AddNewEquipmentVariables>;
  /* Allow users to pass in custom DataConnect instances */
  (dc: DataConnect, vars: AddNewEquipmentVariables): MutationRef<AddNewEquipmentData, AddNewEquipmentVariables>;
  operationName: string;
}
export const addNewEquipmentRef: AddNewEquipmentRef;

export function addNewEquipment(vars: AddNewEquipmentVariables): MutationPromise<AddNewEquipmentData, AddNewEquipmentVariables>;
export function addNewEquipment(dc: DataConnect, vars: AddNewEquipmentVariables): MutationPromise<AddNewEquipmentData, AddNewEquipmentVariables>;

interface GetCropInstancesForFieldRef {
  /* Allow users to create refs without passing in DataConnect */
  (vars: GetCropInstancesForFieldVariables): QueryRef<GetCropInstancesForFieldData, GetCropInstancesForFieldVariables>;
  /* Allow users to pass in custom DataConnect instances */
  (dc: DataConnect, vars: GetCropInstancesForFieldVariables): QueryRef<GetCropInstancesForFieldData, GetCropInstancesForFieldVariables>;
  operationName: string;
}
export const getCropInstancesForFieldRef: GetCropInstancesForFieldRef;

export function getCropInstancesForField(vars: GetCropInstancesForFieldVariables): QueryPromise<GetCropInstancesForFieldData, GetCropInstancesForFieldVariables>;
export function getCropInstancesForField(dc: DataConnect, vars: GetCropInstancesForFieldVariables): QueryPromise<GetCropInstancesForFieldData, GetCropInstancesForFieldVariables>;

interface UpdateTaskStatusRef {
  /* Allow users to create refs without passing in DataConnect */
  (vars: UpdateTaskStatusVariables): MutationRef<UpdateTaskStatusData, UpdateTaskStatusVariables>;
  /* Allow users to pass in custom DataConnect instances */
  (dc: DataConnect, vars: UpdateTaskStatusVariables): MutationRef<UpdateTaskStatusData, UpdateTaskStatusVariables>;
  operationName: string;
}
export const updateTaskStatusRef: UpdateTaskStatusRef;

export function updateTaskStatus(vars: UpdateTaskStatusVariables): MutationPromise<UpdateTaskStatusData, UpdateTaskStatusVariables>;
export function updateTaskStatus(dc: DataConnect, vars: UpdateTaskStatusVariables): MutationPromise<UpdateTaskStatusData, UpdateTaskStatusVariables>;

interface ListFieldsRef {
  /* Allow users to create refs without passing in DataConnect */
  (): QueryRef<ListFieldsData, undefined>;
  /* Allow users to pass in custom DataConnect instances */
  (dc: DataConnect): QueryRef<ListFieldsData, undefined>;
  operationName: string;
}
export const listFieldsRef: ListFieldsRef;

export function listFields(): QueryPromise<ListFieldsData, undefined>;
export function listFields(dc: DataConnect): QueryPromise<ListFieldsData, undefined>;

