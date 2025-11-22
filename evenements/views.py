from rest_framework import viewsets, filters, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from django.utils import timezone
from .models import Departement, Evenement, Etudiant, Inscription
from .serializers import DepartementSerializer, EvenementSerializer, EtudiantSerializer, InscriptionSerializer

class DepartementViewSet(viewsets.ModelViewSet):
    queryset = Departement.objects.all()
    serializer_class = DepartementSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    search_fields = ['nom', 'code']

class EvenementViewSet(viewsets.ModelViewSet):
    queryset = Evenement.objects.all().order_by('date_debut')
    serializer_class = EvenementSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['type_evenement', 'departement']
    search_fields = ['titre', 'description', 'lieu']  # Correction de 'time' à 'titre'

    @action(detail=True, methods=['get'])
    def participants(self, request, pk=None):
        evenement = self.get_object()
        inscriptions = evenement.inscriptions.filter(statut='CONFIRMEE')  # Correction de 'CONFIRWEE'
        serializer = InscriptionSerializer(inscriptions, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def a_venir(self, request):
        evenements = Evenement.objects.filter(date_debut__gte=timezone.now())  # Correction de '__gte'
        serializer = self.get_serializer(evenements, many=True)  # Correction de la syntaxe
        return Response(serializer.data)

    @action(detail=True, methods=['get'])
    def nombre_participants(self, request, pk=None):
        evenement = self.get_object()
        count = evenement.inscriptions.filter(statut='CONFIRMEE').count()  # Correction de 'CONFIRWEE'
        return Response({'nombre_participants': count})

class EtudiantViewSet(viewsets.ModelViewSet):
    queryset = Etudiant.objects.all().order_by('nom')
    serializer_class = EtudiantSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['niveau_etudes']
    search_fields = ['nom', 'prenom', 'numero_etudiant', 'email']

    @action(detail=True, methods=['get'])
    def inscriptions(self, request, pk=None):
        etudiant = self.get_object()
        inscriptions = etudiant.inscriptions.all()
        serializer = InscriptionSerializer(inscriptions, many=True)
        return Response(serializer.data)

class InscriptionViewSet(viewsets.ModelViewSet):
    queryset = Inscription.objects.all().order_by('-date_inscription')
    serializer_class = InscriptionSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['statut', 'present']  # Correction de 'static' à 'statut'
    search_fields = ['etudiant__nom', 'etudiant__prenom', 'evenement__titre']  # Correction des champs de recherche

    @action(detail=True, methods=['post'])
    def confirmer(self, request, pk=None):
        inscription = self.get_object()
        inscription.statut = 'CONFIRMEE'  # Correction de 'status' à 'statut'
        inscription.save()
        serializer = self.get_serializer(inscription)
        return Response(serializer.data)

    @action(detail=True, methods=['post'])
    def annuler(self, request, pk=None):
        inscription = self.get_object()
        inscription.statut = 'ANNULEE'  # Correction de 'status' à 'statut'
        inscription.save()
        serializer = self.get_serializer(inscription)
        return Response(serializer.data)

    @action(detail=True, methods=['post'])
    def marquer_present(self, request, pk=None):
        inscription = self.get_object()
        if inscription.statut != 'CONFIRMEE':  # Correction de 'status' à 'statut'
            return Response(
                {'error': 'Seules les inscriptions confirmées peuvent être marquées comme présentes.'},
                status=status.HTTP_400_BAD_REQUEST  # Correction du code d'erreur
            )
        inscription.present = True
        inscription.save()
        serializer = self.get_serializer(inscription)
        return Response(serializer.data)